"""G-invariant blocking sets with cap C via SAT, G = icosahedral A5 < PGL(3,p) (p = +-1 mod 5).
usage: orbsat.py p Cmax  -> for C = 3..Cmax decide existence of G-invariant blocking set with cap <= C, and minimise size."""
import os, sys, json, itertools, collections, time
import numpy as np
from pg import coords, incid, index_of
from icosa import axes
from analyze import stabilizer
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
def group(p):
    F,T,W=axes(p); S=sorted(set(F+T+W)); co=coords(p)
    G=stabilizer(p,S,co); return G,co
def orbits_of(p,G,co):
    N=len(co); seen=-np.ones(N,int); orbs=[]
    allc=co.T
    imgs=[]
    for g in G:
        im=(g@allc)%p
        imgs.append(np.array([index_of(v,p) for v in im.T]))
    for P in range(N):
        if seen[P]>=0: continue
        O=sorted(set(int(im[P]) for im in imgs))
        for Q in O: seen[Q]=len(orbs)
        orbs.append(O)
    return orbs,seen
def solve(p,C,orbs,M,minimize=True,timeout=None):
    t_start=time.time()
    # line orbits are not needed: just impose constraints for all lines (redundant but fine)
    nO=len(orbs); N=M.shape[1]
    W=np.zeros((nO,N),int)
    for i,O in enumerate(orbs): W[i]=M[O].sum(0)
    lines=set()
    cons=[]; top=nO
    rows=set()
    clauses=[]
    for l in range(N):
        key=tuple(W[:,l])
        if key in rows: continue
        rows.add(key)
        lits=[i+1 for i in range(nO) if W[i,l]>0]
        clauses.append(lits)
        wl=[]
        for i in range(nO): wl+= [i+1]*int(W[i,l])
        if len(wl)>C:
            enc=CardEnc.atmost(lits=wl,bound=C,top_id=top,encoding=EncType.seqcounter)
            clauses+=enc.clauses; top=max(top,enc.nv)
    sizes=[len(O) for O in orbs]
    best=None; proven=True
    with Solver(name='cadical153',bootstrap_with=clauses) as s:
        while s.solve():
            m=s.get_model(); sel=[i for i in range(nO) if m[i]>0]
            Spts=sorted(P for i in sel for P in orbs[i])
            L=M[Spts].sum(0); assert L.min()>=1 and L.max()<=C
            best=Spts
            if not minimize or (timeout and time.time()-t_start>timeout): proven=False; break
            # require strictly smaller size
            wl=[]
            for i in range(nO): wl+=[i+1]*sizes[i]
            enc=CardEnc.atmost(lits=wl,bound=len(Spts)-1,top_id=top,encoding=EncType.seqcounter)
            for c in enc.clauses: s.add_clause(c)
            top=max(top,enc.nv)
    return best if best is None else (best,proven)
if __name__=='__main__':
    import groups3 as GR
    name=sys.argv[1]; p=int(sys.argv[2]); Cmax=int(sys.argv[3]); extra=int(sys.argv[4]) if len(sys.argv)>4 else 1
    t=time.time(); G=getattr(GR,name)(p); co=coords(p); _,M=incid(p)
    orbs,_=orbits_of(p,G,co)
    print(f'p={p} |G|={len(G)} #orbits={len(orbs)} orbit sizes={dict(sorted(collections.Counter(len(O) for O in orbs).items()))}',flush=True)
    found=0
    for C in range(3,Cmax+1):
        b=solve(p,C,orbs,M,timeout=float(os.environ.get('MINT','60')))
        if b is not None: b,prov=b
        print(f'  C={C}: ' + ('none' if b is None else (f'min G-invariant size {len(b)}' if prov else f'G-invariant size {len(b)} (minimisation timed out)')) + f'  t={time.time()-t:.0f}s',flush=True)
        if b is not None:
            json.dump({'p':p,'C':C,'points':b},open(f'sets/{name}_p{p}_C{C}.json','w')); found+=1
            if found>=extra: break
