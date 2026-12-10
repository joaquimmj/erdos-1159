import itertools,sys
from geom import pg
from pysat.card import CardEnc,EncType
q=7;s=17
F,pts,lines,idx=pg(q); n=len(pts)
cl=[]
for L in lines:
    for bits in itertools.product([0,1],repeat=len(L)):
        if sum(bits) not in (1,2,4):
            cl.append([(-(L[i]+1) if b else L[i]+1) for i,b in enumerate(bits)])
enc=CardEnc.equals(lits=list(range(1,n+1)),bound=s,top_id=n,encoding=EncType.seqcounter)
P0=idx[(0,0,1)]
L0=[i for i,p in enumerate(pts) if p[0]==0]
L1=[i for i,p in enumerate(pts) if p[1]==0]
units=[[P0+1]]+[[-(i+1)] for i in L0 if i!=P0]
extra=CardEnc.equals(lits=[i+1 for i in L1],bound=4,top_id=enc.nv+10)
C=cl+enc.clauses+units+extra.clauses
nv=max(abs(l) for c in C for l in c)
with open('q7s17.cnf','w') as f:
    f.write(f'p cnf {nv} {len(C)}\n')
    for c in C: f.write(' '.join(map(str,c))+' 0\n')
import json; json.dump({'q':q,'n':n,'P0':P0,'L0':L0,'L1':L1},open('q7s17.frame.json','w'))
print(n,nv,len(C))
