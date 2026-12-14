import json
from own_cp import solve, profiles_lowV
for q in (7,9):
    O=q*q; A=0; B=q*q+q
    for tag,oth in (('allU2',[(0,(0,q+1,0,0))]),('V<2',profiles_lowV(q))):
        r=solve(q,[O,A,B],1,others=oth,T=60); r.pop('S',None); r['tag']=tag; print(json.dumps(r),flush=True)
# conic k=8 at q=7 (own conic y=x^2 -> points (x,x^2,1) plus (0,1,0))
q=7; C=[q*q]+[q*x+(x*x)%q for x in range(q)]
r=solve(q,C,1,T=60); r.pop('S',None); r['tag']='own conic'; print(json.dumps(r),flush=True)
# collinear k=7 on l_inf missing (1,0,0): should be exact problem
