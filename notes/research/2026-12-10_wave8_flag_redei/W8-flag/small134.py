import json
from fixq import run134
exec(open('pc.py').read())
for r in (5,7,9):
    F,st,sol=run134(r,{r-1:5*r+6, r-2:r-3},90)
    W={k:v for k,v in sol.items() if v and k[0] in 'xzwu'}
    print('r',r,'q',3*r+2,st,'linear viol',len(F.check(W)),'pair viol',pairs_check(F,W),flush=True)
    json.dump({str(k):v for k,v in W.items()},open(f'w134_q{3*r+2}.json','w'))
