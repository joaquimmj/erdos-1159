import sys,itertools,time
from pg import pg
from pysat.card import CardEnc,EncType
from pysat.solvers import Cadical153
q=int(sys.argv[1]); sizes=[int(a) for a in sys.argv[2:]]
pts,lines=pg(q); n=len(pts)
for s in sizes:
    cl=[]
    for L in lines:
        for bits in itertools.product([0,1],repeat=len(L)):
            if sum(bits) not in (1,2,4):
                cl.append([ (-(L[i]+1) if b else (L[i]+1)) for i,b in enumerate(bits)])
    enc=CardEnc.equals(lits=list(range(1,n+1)),bound=s,top_id=n,encoding=EncType.seqcounter)
    # symmetry: WLOG point 0 in S (point-transitive)
    S=Cadical153(bootstrap_with=cl+enc.clauses+[[1]])
    t=time.time(); r=S.solve(); 
    res=None
    if r:
        m=S.get_model(); X=[i for i in range(n) if m[i]>0]
        spec={}
        for L in lines:
            k=len(set(L)&set(X)); spec[k]=spec.get(k,0)+1
        res=(len(X),spec)
    print(q,s,r,res,round(time.time()-t,1),flush=True)
