import json
from own_cp import solve, profiles_lowV
q=9; O=q*q; A=0; B=q*q+q
for tag,oth in (('allU2',[(0,(0,q+1,0,0))]),('V<2',profiles_lowV(q))):
    r=solve(q,[O,A,B],1,others=oth,T=60); r.pop('S',None); r['tag']=tag; print(json.dumps(r),flush=True)
for d in (1,2):
    r=solve(q,[O],d,T=60); r.pop('S',None); r['tag']='k1 control'; print(json.dumps(r),flush=True)
