import json, itertools, sympy as sp
from collections import Counter
B=json.load(open('scratch/atk/W9-triangle/ls_witness.json'))
typ=lambda p:'C' if p==0 else ('A' if p<=6 else 'B')
pc=Counter()
for b in B:
  for x,y in itertools.combinations(b,2): pc[frozenset((x,y))]+=1
print('pairs ok', len(pc)==171 and all(v==1 for v in pc.values()))
comp=Counter(''.join(sorted(typ(p) for p in b)) for b in B); print(comp)
prof={}
for p in range(19):
  c=Counter(len(b) for b in B if p in b); a2,a3,a4=c[2],c[3],c[4]; a1=12-a2-a3-a4
  prof.setdefault(typ(p),set()).add((a1,a2,a3,a4))
print(prof)
# z uniqueness
q=11;s=19;t={1:90,2:15,3:4,4:24}
Sprof=[(4,3,0,5)]*6+[(5,1,1,5)]*12+[(6,0,0,6)]
offs=[]
for b4 in range(3):
 for b3 in range(5):
  for b2 in range(8):
   if b2+2*b3+3*b4==7: offs.append((12-b2-b3-b4,b2,b3,b4))
print(offs)
z=sp.symbols('z0:%d'%len(offs))
eqs=[sum(z)-(q*q+q+1-s)]
for i in range(4):
  eqs.append(sum(z[k]*offs[k][i] for k in range(len(offs)))-(t[i+1]*(q+1-(i+1))))
  for j in range(i,4):
    tot = t[i+1]*(t[j+1]-1) if i==j else t[i+1]*t[j+1]
    sP=sum(a[i]*(a[j]-(1 if i==j else 0)) for a in Sprof)
    eqs.append(sum(z[k]*offs[k][i]*(offs[k][j]-(1 if i==j else 0)) for k in range(len(offs)))-(tot-sP))
sol=sp.linsolve(eqs,z); print(sol)
M=sp.Matrix([[sp.diff(e,v) for v in z] for e in eqs]); print('rank',M.rank())
