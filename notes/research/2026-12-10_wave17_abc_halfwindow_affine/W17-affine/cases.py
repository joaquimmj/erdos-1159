import sys,itertools,time
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
from ag import ag_lines
from sat_aff import window
def orbit_reps(p,k):
    seen=set(); reps=[]
    for S in itertools.combinations(range(p),k):
        if S in seen: continue
        orb=set()
        for a in range(1,p):
            for b in range(p):
                orb.add(tuple(sorted((a*x+b)%p for x in S)))
        seen|=orb
        rep=next(T for T in sorted(orb) if T[0]==0 and T[1]==1)
        reps.append((rep,len(orb)))
    return reps
def run(p,C,rep,solver='cadical195',proof=False):
    L=ag_lines(p); n=p*p; cnf=CNF(); top=n
    for l in L:
        lits=[x+1 for x in l]; cnf.append(lits)
        e=CardEnc.atmost(lits,bound=C,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
    for x in range(p): cnf.append([x*p+0+1] if x in rep else [-(x*p+0+1)])
    cnf.append([0*p+1+1])
    W=window(p,C); lits=list(range(1,n+1))
    e=CardEnc.atleast(lits,bound=W[0],top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
    e=CardEnc.atmost(lits,bound=W[-1],top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
    s=Solver(name=solver,bootstrap_with=cnf.clauses,with_proof=proof); r=s.solve()
    M=[v-1 for v in s.get_model() if 0<v<=n] if r else None
    if proof and not r:
        tag=f'ag{p}_c{C}_'+'-'.join(map(str,rep)); cnf.to_file(tag+'.cnf'); open(tag+'.drat','w').write('\n'.join(s.get_proof()))
    return r,M
if __name__=="__main__":
    p=int(sys.argv[1]); C=int(sys.argv[2]); solver=sys.argv[3] if len(sys.argv)>3 else 'cadical195'
    reps=orbit_reps(p,C); print('orbits',reps,'total',sum(o for _,o in reps),flush=True)
    for rep,_ in reps:
        t=time.time(); r,M=run(p,C,rep,solver,proof=(len(sys.argv)>4))
        print(rep,'SAT' if r else 'UNSAT',round(time.time()-t,1),M,flush=True)
        if r: break
