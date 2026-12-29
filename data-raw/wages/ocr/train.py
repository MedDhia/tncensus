import torch,torch.nn as nn,pickle,glob,random,sys,time,numpy as np,cv2,hashlib,os
torch.manual_seed(0); random.seed(0); torch.set_num_threads(4)
class Net(nn.Module):
    def __init__(s):
        super().__init__()
        def b(i,o,p): return nn.Sequential(nn.Conv2d(i,o,3,padding=1,bias=False),nn.BatchNorm2d(o),nn.ReLU(),nn.MaxPool2d(p))
        s.c=nn.Sequential(b(1,24,(2,2)),b(24,48,(2,1)),b(48,72,(2,1)),b(72,96,(2,1)),nn.Conv2d(96,128,(2,3),padding=(0,1)),nn.ReLU())
        s.h=nn.Sequential(nn.Dropout(.1),nn.Conv1d(128,128,5,padding=2),nn.ReLU(),nn.Conv1d(128,11,1))
    def forward(s,x): return s.h(s.c(x).squeeze(2)).permute(2,0,1).log_softmax(2)
def aug(i):
    i=i.astype(np.float32); 
    if random.random()<.7:
        M=np.float32([[random.uniform(.88,1.08),random.uniform(-.12,.12),random.uniform(-2,5)],[0,random.uniform(.82,1.15),random.uniform(-3,3)]]); i=cv2.warpAffine(i,M,(160,32),borderValue=255)
    if random.random()<.3: i=cv2.GaussianBlur(i,(3,3),0)
    if random.random()<.3: i=(cv2.erode if random.random()<.6 else cv2.dilate)(i,np.ones((2,2),np.uint8))
    if random.random()<.4: i=i+np.random.normal(0,random.uniform(4,25),i.shape)
    if random.random()<.2: i[np.random.rand(32,160)<.03]=random.choice([0,255])
    return np.clip(i,0,255)
def dec(o):
    p=o.exp(); c,k=p.max(2); out=[]
    for j in range(o.shape[1]):
        s='';q=1.;l=0
        for t in range(o.shape[0]):
            a=int(k[t,j]); q=min(q,float(c[t,j]))
            if a and a!=l: s+=str(a-1)
            l=a
        out.append((s,q))
    return out
def ten(x): return torch.from_numpy((255-np.stack(x).astype(np.float32))/255)[:,None]
if __name__=='__main__':
    ho=lambda f:int(hashlib.md5(os.path.basename(f).rsplit('_',1)[0].encode()).hexdigest(),16)%6==0
    if len(sys.argv)>2 and sys.argv[2]=='all': ho=lambda f:False
    tr=[];va=[]
    for f in glob.glob('crops/*.pkl'): (va if ho(f) else tr).extend(pickle.load(open(f,'rb')))
    # labels keep leading zeros out: "0.383" is stored as 383
    print(len(tr),len(va)); n=Net(); E=int(sys.argv[1]); B=128; S=E*(len(tr)//B); op=torch.optim.AdamW(n.parameters(),2e-3,weight_decay=1e-2); sc=torch.optim.lr_scheduler.OneCycleLR(op,4e-3,total_steps=S+1); L=nn.CTCLoss(zero_infinity=True); t=time.time()
    for e in range(E):
        random.shuffle(tr); n.train(); tot=0
        for i in range(0,len(tr)-B+1,B):
            b=tr[i:i+B]; o=n(ten([aug(x[0]) for x in b])); y=torch.tensor([int(c)+1 for x in b for c in x[1]]); l=L(o,y,torch.full((B,),o.shape[0]),torch.tensor([len(x[1]) for x in b])); op.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(n.parameters(),5); op.step(); sc.step(); tot+=l.item()
        n.eval(); torch.save(n.state_dict(),'net.pt' if len(sys.argv)<3 else 'net_all.pt'); ok=pk=bo=ag=0; bad=[]
        with torch.no_grad():
            for i in range(0,len(va),512):
                for x,(s,q) in zip(va[i:i+512],dec(n(ten([x[0] for x in va[i:i+512]])))):
                    s=s.lstrip('0'); ok+=s==x[1]; pk+=x[2]==x[1]
                    if s==x[2]: ag+=1; bo+=s!=x[1]
        print(e,round(tot/(len(tr)//B),4),'own',ok/max(1,len(va)),'pp',pk/max(1,len(va)),'agree',ag/max(1,len(va)),'both wrong',bo,round(time.time()-t),flush=True)
        if e==E-1:
            with open('bothwrong.txt','w') as fh, torch.no_grad():
                for i in range(0,len(va),512):
                    for x,(s,q) in zip(va[i:i+512],dec(n(ten([x[0] for x in va[i:i+512]])))):
                        if s.lstrip('0')==x[2]!=x[1]: fh.write(f'{x[1]} read {x[2]} {q:.2f}\n')
