import itertools,time
from pg import pg
from pysat.card import CardEnc,EncType
from pysat.solvers import Cadical153
q=7;s=17
pts,lines=pg(q); n=len(pts); idx={p:i for i,p in enumerate(pts)}
cl=[]
for L in lines:
    for bits in itertools.product([0,1],repeat=len(L)):
        if sum(bits) not in (1,2,4):
            cl.append([(-(L[i]+1) if b else L[i]+1) for i,b in enumerate(bits)])
enc=CardEnc.equals(lits=list(range(1,n+1)),bound=s,top_id=n,encoding=EncType.seqcounter)
P0=idx[(0,0,1)]
L0=[i for i,p in enumerate(pts) if p[0]%q==0]   # x=0 line through P0
L1=[i for i,p in enumerate(pts) if p[1]%q==0]   # y=0 line through P0
assert P0 in L0 and P0 in L1 and len(L0)==8
units=[[P0+1]]+[[-(i+1)] for i in L0 if i!=P0]
# L1 is a 4-line: exactly 3 of its other points in S
extra=CardEnc.equals(lits=[i+1 for i in L1],bound=4,top_id=enc.nv+10)
S=Cadical153(bootstrap_with=cl+enc.clauses+units+extra.clauses)
t=time.time(); print('s17 frame (P0 in S, x=0 tangent, y=0 4-line):',S.solve(),round(time.time()-t,1),flush=True)
