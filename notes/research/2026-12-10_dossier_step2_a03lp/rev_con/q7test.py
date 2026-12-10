import sys, random, itertools, subprocess, os
from pysat.formula import CNF
from pysat.solvers import Solver
A='scratch/dos/constraints/aug.py'
p=7; random.seed(int(sys.argv[1])); ntr=int(sys.argv[2])
def models(text,n,cap=3000):
    f=CNF(from_string=text); out=set()
    with Solver(name='cd19',bootstrap_with=f.clauses) as s:
        while s.solve():
            m=tuple(s.get_model()[:n]); out.add(m); s.add_clause([-l for l in m])
            if len(out)>=cap: return out,True
    return out,False
stats={}
tr=0
while tr<ntr:
    k=random.randint(2,7); v=[random.randint(0,6) for _ in range(3)]
    v1,v2,v3=v
    if v1<1 or v1+v2+v3+k!=p+1: continue
    s=1+3*k+v2+2*v3
    sl=list(range(2,p)); random.shuffle(sl)
    M=sl[:k-2]; T=sl[k-2:k-2+v1-1]; B2=sl[k-2+v1-1:k-2+v1-1+v2]; B3=sl[k-2+v1-1+v2:]
    f=lambda L: ','.join(map(str,sorted(L))) or '-'
    t=random.randint(2,p-1); Z=sorted(random.sample(range(1,p),3))
    args=['--p','7',str(k),str(s),f'{v1},{v2},{v3}',f(M),f(T),f(B2),f(B3),str(t),','.join(map(str,Z))]
    pl=subprocess.run(['python3',A,'plain']+args,capture_output=True,text=True).stdout
    mp,capd=models(pl,49)
    if capd: continue
    tr+=1
    res=[]
    for var in ['A','B','AB']:
        r=subprocess.run(['python3',A,var]+args,capture_output=True,text=True)
        if r.returncode:
            res.append((var,'ASSERT',len(mp)==0, r.stderr.strip().split('\n')[-1][:60])); continue
        ma,_=models(r.stdout,49)
        res.append((var,len(ma),ma==mp))
    print(k,s,v,len(mp),res,flush=True)
