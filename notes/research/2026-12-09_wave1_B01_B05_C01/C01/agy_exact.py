import sys, math, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from math import gcd, log

def Dd(d): return sum((-1)**j/math.factorial(j) for j in range(d+1))

def valuesets(q,d):
    V={}
    for u in range(q):
        V[u]=frozenset((pow(x,d,q)+u*x)%q for x in range(q))
    return V

def solve(q,d,k,V,sym):
    # vars x_alpha = alpha+1
    clauses=set()
    for u in range(q):
        Vu=V[u]
        for v in range(q):
            cl=tuple(sorted(((a+v)%q)+1 for a in Vu))
            clauses.add(cl)
    s=Cadical153()
    for cl in clauses: s.add_clause(list(cl))
    card=CardEnc.atmost(lits=list(range(1,q+1)),bound=k,top_id=q,encoding=EncType.seqcounter)
    for cl in card.clauses: s.add_clause(cl)
    assum=[1,2] if sym else []
    ok=s.solve(assumptions=assum)
    m=s.get_model() if ok else None
    s.delete()
    if ok: return [i-1 for i in m[:q] if i>0]
    return None

def isprime(n): return n>1 and all(n%i for i in range(2,int(n**.5)+1))
if __name__=="__main__":
    d=int(sys.argv[1]); qmax=int(sys.argv[2]); onlycop=int(sys.argv[3]) if len(sys.argv)>3 else 1
    for q in range(d+1,qmax+1):
        if not isprime(q): continue
        g=gcd(d,q-1)
        if onlycop and g!=1: continue
        t=time.time()
        V=valuesets(q,d)
        rho=max(1-len(V[u])/q for u in range(1,q))
        sym=(g==1)
        k=1
        while True:
            S=solve(q,d,k,V,sym)
            if S is not None: break
            k+=1
        agy=1+math.floor(2*log(q)/log(d/(d-1)))
        rnd=math.ceil(2*log(q)/log(1/rho)) if rho>0 else 0
        print(f"q={q} d={d} gcd={g} m={k} S={S} rho={rho:.3f} D_d={Dd(d):.3f} AGYbound={agy} 2lnq/ln(1/rho)={2*log(q)/log(1/rho):.2f} m/lnq={k/log(q):.3f} t={time.time()-t:.1f}",flush=True)
