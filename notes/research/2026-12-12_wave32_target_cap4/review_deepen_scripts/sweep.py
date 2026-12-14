import re,sys,json
import os
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../../../..'))
WDIR = os.path.abspath(os.path.join(HERE, '..'))
from indep_lp import run
p=int(sys.argv[1]); part=int(sys.argv[2]); np_=int(sys.argv[3])
txt=open(os.path.join(REPO, 'results/counting/final_status_p%d.txt'%p)).read()
jobs=[(int(k),int(s),int(t)) for k,s,ts in re.findall(r'k=(\d+) s=(\d+): open, t4 in \[([\d, ]+)\]',txt) if (int(s)-p-1)%3==0 for t in ts.split(',')]
for i,(k,s,t) in enumerate(jobs):
    if i%np_==part: print(json.dumps(run(p,k,s,t)),flush=True)
