import sys,json,itertools,numpy as np
sys.path.insert(0,'scratch/atk/W20-bmy')
from tool import plane,rank_mod,profile
rng=np.random.default_rng(5)
def det(a,b,c):return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def mylift(p,S):
  P,I,L=plane(p);S=sorted(S);n=len(S);pos={s:i for i,s in enumerate(S)}
  # random reps: v = lam*P + p*r  (another lift of the same point)
  lam={s:int(rng.integers(1,p)) for s in S}
  rep={s:[(lam[s]*c+p*int(rng.integers(0,p))) for c in P[s]] for s in S}
  rows=[];rhs=[]
  for l in range(len(P)):
    on=[x for x in L[l] if x in pos]
    if len(on)<3:continue
    for tri in itertools.combinations(on,3):
      vs=[rep[x] for x in tri];d=det(*vs);assert d%p==0
      coef=np.zeros(3*n,dtype=np.int64)
      for w in range(3):
        for k in range(3):
          e=[0,0,0];e[k]=1;args=list(vs);args[w]=e
          coef[3*pos[tri[w]]+k]+=det(*args)
      rows.append(coef%p);rhs.append((-(d//p))%p)
  A=np.array(rows);b=np.array(rhs).reshape(-1,1)
  rA=rank_mod(A,p);rAb=rank_mod(np.hstack([A,b]),p)
  return rA,rAb,rA==rAb,len(rows)-rA
base='scratch/atk/'
K=json.load(open(base+'W2-pclosed-test/A11_cap4_p11.json'))
for S in K[:2]:print('p11',len(S),dict(profile(11,S)[1]),mylift(11,S))
out=[]
for f in ['A03/cap4_p7.json','W4-steiner/cap4_p7_my.json']:
  for S in json.load(open(base+f)):
    ld,t=profile(7,S);n=len(S);D=t[2]+.75*t[3]-n
    if D<0 or n in(13,15,16): out.append((n,D,mylift(7,S)))
seen=set()
for o in out:
  if (o[0],o[1],o[2][2]) in seen: continue
  seen.add((o[0],o[1],o[2][2]));print('p7',o)
