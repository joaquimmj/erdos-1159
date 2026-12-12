import sys,itertools,numpy as np
sys.path.insert(0,'scratch/atk/W20-bmy')
from tool import plane
rng=np.random.default_rng(1)
def check(p,S,blowdbl_frac=0.3):
  P,I,Lines=plane(p);pos={s:i for i,s in enumerate(S)};n=len(S)
  pts=[[pos[x] for x in Lines[l] if x in pos] for l in range(len(P))]
  pts=[o for o in pts if len(o)>=2]
  a=rng.normal(size=n)
  blown=[o for o in pts if len(o)>=3 or rng.random()<blowdbl_frac]
  unbl=[o for o in pts if len(o)==2 and o not in blown]
  b=rng.normal(size=len(blown))
  # direct
  e=3+len(blown)-2*a.sum()-2*b.sum()+sum(a[o[0]]*a[o[1]] for o in unbl)+sum(b[k]*a[i] for k,o in enumerate(blown) for i in o)
  h=-3+a.sum(); ecoef=[1+b[k]-sum(a[i] for i in o) for k,o in enumerate(blown)]
  KD2=h*h-sum(c*c for c in ecoef)
  Gd=3*e-KD2
  Gf=-(a*a).sum()+sum(a[o[0]]*a[o[1]] for o in unbl)
  for k,o in enumerate(blown):
    m=len(o);v=a[o];A=v.sum()
    Gf+=.25*sum((v[i]-v[j])**2 for i,j in itertools.combinations(range(m),2))+(4-m)/4*(v*v).sum()+(b[k]+A/2-2)**2
  return Gd,Gf
import json
base='scratch/atk/'
for f,p in [('A03/cap4_p7.json',7),('W2-pclosed-test/A11_cap4_p11.json',11)]:
  for S in json.load(open(base+f))[:3]:
    print(p,len(S),check(p,sorted(S)))
# also a set with 5+ points per line (general check, identity should hold for any k)
P,I,L=plane(7);S=list(range(0,30,1));print('gen',check(7,S))
