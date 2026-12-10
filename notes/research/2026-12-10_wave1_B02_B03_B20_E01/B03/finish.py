import sys, numpy as np, glob, re, time, math
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix
sys.path.insert(0,'/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/scripts')

def plane(p):
    # same indexing as eK.c: point/line idx -> triple
    def tri(i):
        if i<p*p: return (i//p, i%p, 1)
        if i<p*p+p: return (i-p*p,1,0)
        return (1,0,0)
    N=p*p+p+1
    T=np.array([tri(i) for i in range(N)])
    inc=(T@T.T)%p==0  # inc[l,P]
    L=np.array([np.nonzero(inc[l])[0] for l in range(N)])
    return L

def feasible(L, E, S, k_total_fn, tlimit=60):
    """find T (disjoint from S) meeting all lines in E, with load_S + load_T <= cap(l)."""
    N=L.shape[0]
    rows=[];cols=[]
    for l in range(N):
        for P in L[l]: rows.append(l); cols.append(P)
    A=csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(N,N))
    loadS=np.asarray(A[:,S].sum(axis=1)).ravel() if len(S) else np.zeros(N)
    ub_pt=np.ones(N); ub_pt[S]=0
    caps=k_total_fn(loadS)-loadS
    cons=[LinearConstraint(A, -np.inf, caps)]
    lb=np.zeros(N); lb[E]=1
    cons.append(LinearConstraint(A, lb, np.full(N,np.inf)))
    res=milp(c=np.zeros(N), constraints=cons, integrality=np.ones(N), bounds=Bounds(np.zeros(N),ub_pt),
             options={"time_limit":tlimit})
    if res.status==0: return True, np.nonzero(res.x>0.5)[0]
    if res.status==2: return False, None
    return None, None

def greedy_estimator(L, E, k):
    """Theorem-1 procedure: process E, pick free point on line minimizing pessimistic estimator increase.
    returns True if succeeded with T-load <= k."""
    N=L.shape[0]; q=L.shape[1]-1
    PL=[[] for _ in range(N)]
    for l in range(N):
        for P in L[l]: PL[P].append(l)
    PL=np.array(PL)
    x=np.zeros(N,int); Eset=set(E.tolist()); T=[]
    for l in E:
        if x[l]>0: continue
        best=None
        for P in L[l]:
            ls=PL[P]
            if (x[ls]>=k).any(): continue
            # increase in sum C(x,k) proxy with weights: use sum of C(x_m, k-1) over m != l (greedy)
            sc=sum(math.comb(int(x[m]),k-1)*1e6+ x[m] for m in ls if m!=l)
            if best is None or sc<best[0]: best=(sc,P)
        if best is None: return False, T
        P=best[1]; T.append(P); x[PL[P]]+=1
    return True, T

if __name__=="__main__":
    for fn in sorted(glob.glob(sys.argv[1])):
        m=re.search(r'set_p(\d+)_K(\d+)',fn); p=int(m.group(1)); K=int(m.group(2))
        L=plane(p); N=L.shape[0]
        S=np.loadtxt(fn,dtype=int).reshape(-1)
        A=np.zeros(N,int)
        for l in range(N): A[l]=np.isin(L[l],S).sum()
        E=np.nonzero(A==0)[0]
        out=f"p={p} K={K} |S|={len(S)} maxload={A.max()} empty={len(E)}"
        # (a) pure T-cap needed to block E
        for k in range(1,6):
            ok,T=feasible(L,E,np.array([],int),lambda ls:np.full(N,k))
            if ok: out+=f" | Tcap_exact={k} |T|={len(T)}"; break
        for k in range(1,8):
            ok,T=greedy_estimator(L,E,k)
            if ok: out+=f" | Tcap_greedy={k}"; break
        # (b) total cap with additions only
        for C in range(K,K+4):
            ok,T=feasible(L,E,S,lambda ls:np.full(N,C))
            if ok: out+=f" | total_cap_add_only={C} (+{len(T)} pts)"; break
        print(out,flush=True)
