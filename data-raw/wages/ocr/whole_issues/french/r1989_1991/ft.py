import torch,pickle,glob,random,time,numpy as np,train as T,sys
torch.manual_seed(1);random.seed(1);torch.set_num_threads(4)
HO=['typed_fr_1989_021_015','typed_fr_1989_058_039','typed_fr_1990_054_033']
tr=[];va={}
HP={'pair_vfr-1989-'+x for x in('020-027_029','021-022_024','022-037_038','021-052_054')}|{'pair_vfr-1990-'+x for x in('057-024_026','056-018_021','055-039_042')}
for i,f in enumerate(sorted(glob.glob('tcrops/*.pkl'))):
    k=f[7:-4]; d=pickle.load(open(f,'rb'))
    if k in HO: va[k]=d
    elif k[:4]=='fr93' and i%9==0: va.setdefault('fr93',[]).extend(d)
    elif k in HP: va.setdefault('pair89' if '1989' in k else 'pair90',[]).extend(d)
    elif k[:4]=='fr93': tr+=random.sample(d,len(d)//4)
    else: tr+=d*(6 if '1989' in k and 'typed' in k else 2 if '1989' in k or 'typed' in k else 1)
n=T.Net(); n.load_state_dict(torch.load(''+sys.argv[1]+''))
def ev():
    n.eval(); o=[]
    with torch.no_grad():
        for k,d in va.items():
            r=[];
            for i in range(0,len(d),512): r+=T.dec(n(T.ten([x[0] for x in d[i:i+512]])))
            o.append((k,len(d),'own',round(np.mean([a[0].lstrip('0')==x[1] for a,x in zip(r,d)]),4),'pp',round(np.mean([x[2]==x[1] for x in d]),4)))
    return o
print(len(tr)); print(*ev(),sep='\n',flush=True)
E=int(sys.argv[2]);B=128;S=E*(len(tr)//B);op=torch.optim.AdamW(n.parameters(),5e-4,weight_decay=1e-2);sc=torch.optim.lr_scheduler.OneCycleLR(op,1e-3,total_steps=S+1);L=torch.nn.CTCLoss(zero_infinity=True);t=time.time()
for e in range(E):
    random.shuffle(tr);n.train()
    for i in range(0,len(tr)-B+1,B):
        b=tr[i:i+B];o=n(T.ten([T.aug(x[0]) for x in b]));y=torch.tensor([int(c)+1 for x in b for c in x[1]]);l=L(o,y,torch.full((B,),o.shape[0]),torch.tensor([len(x[1]) for x in b]));op.zero_grad();l.backward();torch.nn.utils.clip_grad_norm_(n.parameters(),5);op.step();sc.step()
    print(e,round(time.time()-t),flush=True);print(*ev(),sep='\n',flush=True);torch.save(n.state_dict(),'net_ft.pt')
