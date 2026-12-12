import json,sys,numpy as np
sys.path.insert(0,'.')
from v import check, load
from stab import norm, inv3
p=19
allp=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
W=[allp[i] for i in json.load(open('scratch/atk/W2-footprint/code/found_p19_C6_s34_min.json'))['points']]
print('W2',check(p,np.array(W)))
_,I,_=load('scratch/atk/W3-sporadic/coords/icosa31_p19.txt'); I=I.tolist()
g=[[2,3,7],[2,11,17],[12,18,7]]
Ws=set(norm(x,p) for x in W)
for name,T in [('g',g),('ginv',inv3(g,p)),('gT',[list(r) for r in zip(*g)])]:
    img=set(norm([sum(T[i][k]*x[k] for k in range(3)) for i in range(3)],p) for x in I)
    print(name, img==Ws, len(img&Ws))
# polar check: 6-secants are polars of some points? check icosa set: 2-fold axes polars
Is=[norm(x,p) for x in I]; Iset=set(Is)
L=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
L=np.array(L); M=(L@np.array(Is).T)%p==0; c=M.sum(1)
six=set(norm(l,p) for l in L[c==6].tolist()); five=set(norm(l,p) for l in L[c==5].tolist())
print('6-sec polars in I:', sum(x in Iset for x in six), '5-sec polars in I:', sum(x in Iset for x in five))
