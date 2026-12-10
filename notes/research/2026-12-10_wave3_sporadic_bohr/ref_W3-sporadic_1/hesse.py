import numpy as np, sys
sys.path.insert(0,'.')
from v import check
from stab import norm, stab
for p in (7,13,19,31,37,43,61,4):
    if p==4: continue
    w=next(x for x in range(2,p) if pow(x,3,p)==1)
    W=[1,w,w*w%p]
    flex=[]
    for a in W:
        flex+= [(0,1,-a),(-a,0,1),(1,-a,0)]
    V=[(1,0,0),(0,1,0),(0,0,1),(1,1,1),(1,w,w*w),(1,w*w,w)]
    for a in (w,w*w): V+=[(1,1,a),(1,a,1),(a,1,1)]
    V=sorted(set(norm(x,p) for x in V)); F=sorted(set(norm(x,p) for x in flex))
    r12=check(p,np.array(V)); r21=check(p,np.array(V+F))
    print(p,'V12',len(V),{k:r12[k] for k in ('blocking','cap','E','quad','minimal','spec')})
    print(p,'H21',len(V+F),{k:r21[k] for k in ('blocking','cap','E','quad','minimal','spec')})
    if p==7: np.savetxt('V12_7.txt',V,fmt='%d',header='p=7')
