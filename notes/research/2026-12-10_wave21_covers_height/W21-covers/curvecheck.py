import numpy as np, json, sys, itertools
from collections import Counter
name=sys.argv[1]
L=np.load(name+'_L.npy'); V=np.load(name+'_V.npy'); mult=np.array(json.load(open(name+'_mult.json')))
top=json.load(open(name+'_conics.json'))
Vn=V/np.linalg.norm(V,axis=1)[:,None]
def mono(P): x,y,z=P[...,0],P[...,1],P[...,2]; return np.stack([x*x,y*y,z*z,x*y,y*z,x*z],-1)
def conic_through(idx):
    A=mono(Vn[list(idx[:5])]); u,s,vh=np.linalg.svd(A); q=vh[5].conj()
    return np.array([[q[0],q[3]/2,q[5]/2],[q[3]/2,q[1],q[4]/2],[q[5]/2,q[4]/2,q[2]]])
def line_conic(l,M):
    # parametrize line: two points spanning it
    u,s,vh=np.linalg.svd(l.reshape(1,3)); P=vh[1].conj(); Q=vh[2].conj()
    A=P@M@P; B=2*(P@M@Q); C=Q@M@Q
    disc=B*B-4*A*C; return abs(disc)/max(abs(A),abs(B),abs(C))**2
mx=max(x[0] for x in top if x[2]==3); rich=[t for t in top if t[2]==3 and t[0]==mx]
print("number of best conics",len(rich))
Ms=[conic_through(t[3]) for t in rich]
for t,M in list(zip(rich,Ms))[:3]:
    tang=[i for i in range(len(L)) if line_conic(L[i],M)<1e-7]
    print("I_m",t[0],"tangent lines",len(tang), "tangent at vertex?",[ [v for v in t[3] if abs(L[i]@V[v])<1e-8] for i in tang])
# pairwise intersections among best conics
cnt=Counter()
for i,j in itertools.combinations(range(len(rich)),2):
    cnt[len(set(rich[i][3])&set(rich[j][3]))]+=1
print("shared vertices between pairs of best conics",cnt)
per=Counter(v for t in rich for v in t[3]); print("conics per 4-point",Counter(per.values()))
