"""Variance-aware Lovett-Meka edge walk (Wright-Fisher-type) for rounding x0 = c/(q+1) * 1
to a 0/1 vector with every line load in [lo, hi], in the cyclic model of PG(2,p).

dx = gamma * Sigma^{1/2} g projected (in Sigma-metric) orthogonal to tight lines,
Sigma = diag(x(1-x)) on alive coords.  Tight line: load <= lo+eps or >= hi-eps.
Coordinates frozen when x<delta (->0) or x>1-delta (->1).
Stops when projection kills most of the motion (stall) or all coords integral.
Then: final rounding of the remaining fractional coords by CP-SAT (min max-load, all loads >=1).
"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla, sys, time, json
import singer

def line_matrix(P, lines):
    N=P.N; k=len(lines); q1=len(P.D)
    rows=np.repeat(np.arange(k),q1)
    cols=((P.D[None,:]+np.asarray(lines)[:,None])%N).ravel()
    return sp.csr_matrix((np.ones(k*q1),(rows,cols)),shape=(k,N))

def walk(p, c, lo=1.0, hi=None, gamma=0.08, delta=1e-3, eps=0.05, seed=0, maxsteps=20000, verbose=False):
    rng=np.random.default_rng(seed)
    P=singer.Plane(p); N=P.N; q=p
    x=np.full(N, c/(q+1))
    stats=[]
    stall=0
    for step in range(maxsteps):
        alive=(x>delta)&(x<1-delta)
        x[x<=delta]=0.0; x[x>=1-delta]=1.0
        na=alive.sum()
        if na==0: break
        L=P.loads(x)
        tight=np.where((L<=lo+eps)|((L>=hi-eps) if hi is not None else False))[0]
        sig2=np.where(alive, x*(1-x), 0.0)
        g=rng.standard_normal(N)*np.sqrt(sig2)
        if len(tight)>0:
            A=line_matrix(P,tight)
            As=A.multiply(sig2[None,:]).tocsr()
            G=(As@A.T).tocsr()
            # drop lines without alive mass
            dg=G.diagonal()
            keep=dg>1e-12
            if keep.sum()>0:
                A=A[keep]; As=As[keep]; G=G[keep][:,keep]
                b=A@g
                y,info=spla.cg(G,b,rtol=1e-8,maxiter=500)
                v=g-As.T@y
            else:
                v=g
        else:
            v=g
        nv=np.linalg.norm(v); ng=np.linalg.norm(g)
        ratio=nv/max(ng,1e-300)
        if step==0: lastna=na; laststep=0
        if na<lastna*0.995: lastna=na; laststep=step
        if step-laststep>60: break
        # step, limited so no alive coordinate jumps by more than half its distance outside
        x=x+gamma*v
        x=np.clip(x,0,1)
        if verbose and step%50==0:
            print(step, "alive",na,"tight",len(tight),"ratio",round(ratio,3),"minL",round(L.min(),3),"maxL",round(L.max(),3),"sum",round(x.sum(),1),flush=True)
    x[x<=delta]=0.0; x[x>=1-delta]=1.0
    return P,x,step

def finish_cpsat(P,x,timelimit=60,Cmax=None):
    """round remaining fractional coords: minimise max load s.t. every load>=1."""
    from ortools.sat.python import cp_model
    N=P.N
    ones=np.where(x==1.0)[0]; frac=np.where((x>0)&(x<1))[0]
    base=np.zeros(N); base[ones]=1
    Lb=np.rint(P.loads(base)).astype(int)
    # lines touched by fractional coords
    m=cp_model.CpModel()
    var={int(i):m.NewBoolVar(f"x{i}") for i in frac}
    cap=m.NewIntVar(int(Lb.max()), int(Lb.max())+len(frac), "cap")
    # for each line, find fractional points on it: line t contains D+t; point i in line t iff i-t in D
    fracset=set(int(i) for i in frac)
    onl={}
    for i in frac:
        for d in P.D:
            t=int((i-d)%N); onl.setdefault(t,[]).append(int(i))
    infeasible_lines=0
    for t in range(N):
        vs=onl.get(t,[])
        if Lb[t]==0:
            if not vs: infeasible_lines+=1; continue
            m.Add(sum(var[i] for i in vs)>=1)
        if vs:
            m.Add(Lb[t]+sum(var[i] for i in vs)<=cap)
    if infeasible_lines: return None, infeasible_lines
    # hint with rounding
    for i in frac: m.AddHint(var[int(i)], int(x[i]>0.5))
    if Cmax is not None: m.Add(cap<=Cmax)
    m.Minimize(cap)
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=timelimit; s.parameters.num_workers=2
    r=s.Solve(m)
    if r not in (cp_model.OPTIMAL,cp_model.FEASIBLE): return None,-1
    S=list(ones)+[i for i in frac if s.Value(var[int(i)])]
    return np.array(sorted(S)), s.StatusName(r)

if __name__=="__main__":
    p=int(sys.argv[1]); c=float(sys.argv[2]); hi=float(sys.argv[3]); seed=int(sys.argv[4]) if len(sys.argv)>4 else 0
    t0=time.time()
    P,x,steps=walk(p,c,hi=hi,seed=seed,verbose=True)
    nf=int(((x>0)&(x<1)).sum()); n1=int((x==1).sum())
    L=P.loads(x)
    print("steps",steps,"ones",n1,"frac",nf,"fracmass",round(x[(x>0)&(x<1)].sum(),2),"L range",round(L.min(),3),round(L.max(),3),"time",round(time.time()-t0,1))
    S,st=finish_cpsat(P,x)
    if S is None: print("finish failed",st)
    else:
        Li=P.int_loads(S)
        print("RESULT p",p,"size",len(S),"min",Li.min(),"max",Li.max(),st,"time",round(time.time()-t0,1))
