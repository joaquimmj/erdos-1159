import sys,itertools,pickle,numpy as np
from collections import Counter
from geom import pg,incidence
import canon
from metrics import cover_number
q=7
F,pts,lines,idx=pg(q); n=len(pts); pl=incidence(lines,n); LS=[set(L) for L in lines]
canon.setup(lines)
# frame stabiliser: [[a,0,0],[0,b,0],[c,d,1]] acting on column vectors
G=[]
for a in range(1,q):
  for b in range(1,q):
    for c in range(q):
      for d in range(q):
        perm=[]
        for (x,y,z) in pts:
            v=(a*x%q,b*y%q,(c*x+d*y+z)%q)
            # normalise
            for t in v:
                if t: inv=pow(t,-1,q); break
            w=tuple(u*inv%q for u in v)
            # match pts normal form: last nonzero coordinate? pts are (x,y,1),(x,1,0),(1,0,0)
            if w[2]: inv=pow(w[2],-1,q); w=tuple(u*inv%q for u in w)
            elif w[1]: inv=pow(w[1],-1,q); w=tuple(u*inv%q for u in w)
            else: inv=pow(w[0],-1,q); w=tuple(u*inv%q for u in w)
            perm.append(idx[w])
        G.append(perm)
G=np.array(G); print('group',G.shape)
P0=idx[(0,0,1)]
cls=[]
for line in open(sys.argv[1]):
    f=line.split(); cls.append(tuple(int(x) for x in f[1:-1]))
cls=[c for c in cls if len(c)<=6]
from trivial import line_implied
L0=[i for i,p in enumerate(pts) if p[0]==0]; L1=[i for i,p in enumerate(pts) if p[1]==0]
units={P0:True}; units.update({i:False for i in L0 if i!=P0}); l1=lines.index(sorted(L1))
cls=[c for c in cls if not line_implied(c,LS,pl,lambda l:(4,) if l==l1 else (1,2,4),units)]
orb=Counter(); cov=Counter(); inc=Counter()
fpts={'P':P0}; flines={'L0':lines.index(sorted(i for i,p in enumerate(pts) if p[0]==0)) ,'L1':lines.index(sorted(i for i,p in enumerate(pts) if p[1]==0))}
for c in cls:
    v=np.array([abs(l)-1 for l in c]); s=np.array([1 if l>0 else -1 for l in c])
    im=G[:,v]  # |G| x k
    keys=[tuple(sorted(zip(row.tolist(),s.tolist()))) for row in im]
    orb[min(keys)]+=1
    cov[cover_number(list(v),LS,pl)]+=1
    inc[canon.canon(list(c),lines,pl,fpts,flines)]+=1
pickle.dump((cls,orb,inc),open(sys.argv[2],'wb'))
keyof={}

tot=len(cls)
print('clauses',tot,'sizes',sorted(Counter(len(c) for c in cls).items()))
for nm,C in (('projective orbits (frame stabiliser, |G|=1764)',orb),('incidence types',inc)):
    top=C.most_common(10)
    print(nm,': #orbits',len(C),' top10 share',round(sum(v for _,v in top)/tot,3),' top1',top[0][1])
print('cover numbers',sorted(cov.items()))
for k,v in inc.most_common(12): print(v,k)
