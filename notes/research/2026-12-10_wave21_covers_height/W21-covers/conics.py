import numpy as np, itertools, json, sys
from collections import Counter
L=np.load(sys.argv[1]+'_L.npy'); V=np.load(sys.argv[1]+'_V.npy'); mult=json.load(open(sys.argv[1]+'_mult.json'))
n=len(L); nv=len(V); mult=np.array(mult)
Vn=V/np.linalg.norm(V,axis=1)[:,None]
def mono(P): x,y,z=P[...,0],P[...,1],P[...,2]; return np.stack([x*x,y*y,z*z,x*y,y*z,x*z],-1)
MV=mono(Vn)
best={}
combs=np.array(list(itertools.combinations(range(nv),5)))
print("subsets",len(combs),flush=True)
res=Counter(); top=[]
seen=set()
for s in range(0,len(combs),200000):
    C=combs[s:s+200000]
    A=MV[C]                      # (B,5,6)
    u,sv,vh=np.linalg.svd(A)
    ok=sv[:,4]>1e-7               # 5 points impose independent conditions
    Q=vh[:,5,:].conj()            # nullvector  (A @ q = 0)
    vals=np.abs(Q@MV.T)          # (B,nv)
    on=vals<1e-8
    Im=on@mult
    for idx in np.nonzero(ok & (Im>=0))[0]:
        mem=tuple(np.nonzero(on[idx])[0])
        if mem in seen: continue
        seen.add(mem)
        q=Q[idx]; Mq=np.array([[q[0],q[3]/2,q[5]/2],[q[3]/2,q[1],q[4]/2],[q[5]/2,q[4]/2,q[2]]])
        rk=np.linalg.matrix_rank(Mq,tol=1e-8)
        top.append((int(Im[idx]),len(mem),int(rk),tuple(int(x) for x in mem)))
top.sort(reverse=True)
print("distinct conics through>=5 vertices:",len(top))
print("rank distribution",Counter(t[2] for t in top))
d=2; thr=(2/3)*d*n+2*d*(d-1)
print("richness threshold I_m >",thr)
sm=[t for t in top if t[2]==3]
print('smooth conics',len(sm),'I_m distribution top',Counter(t[0] for t in sm).most_common()[:0] or sorted(Counter(t[0] for t in sm).items())[-8:])
for t in sm[:5]: print(t[:3],"mults on it",Counter(mult[list(t[3])].tolist()))
json.dump([(t[0],t[1],t[2],list(map(int,t[3]))) for t in top],open(sys.argv[1]+'_conics.json','w'))
