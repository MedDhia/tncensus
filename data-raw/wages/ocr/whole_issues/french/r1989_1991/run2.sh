python3 cellfix.py > cellfix.log; python3 doubt.py 2>/dev/null; python3 apply.py > apply.log; python3 -c "
from apply import *; pickle.dump(values(),open('values.pkl','wb'))"; python3 odd.py; python3 odd2.py
