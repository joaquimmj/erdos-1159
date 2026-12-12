import numpy as np, sys, time, math
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import csr_matrix
from pgfast import incidence

def setup(L,R):
    N=L.shape[0]
    inR=np.zeros(N,bool); inR[R]=True
    lines=[l for l in range(N) if inR[L[l]].any()]
    return inR,lines

def greedy(L,inR,lines,rng,pt_lines):
    N=L.shape[0]
    unb=np.zeros(N,bool); unb[lines]=True
    B=[]
    # degree = number of unblocked lines through point
    deg=np.array([unb[pt_lines[x]].sum() if inR[x] else -1 for x in range(N)])
    while unb.any():
        m=deg.max(); cand=np.nonzero(deg==m)[0]; x=rng.choice(cand)
        B.append(x)
        for l in pt_lines[x]:
            if unb[l]:
                unb[l]=False
                for y in L[l]:
                    if inR[y]: deg[y]-=1
        deg[x]=-1
    return prune(L,B,lines,pt_lines)

def prune(L,B,lines,pt_lines):
    N=L.shape[0]
    cnt=np.zeros(N,int)
    Bs=set(B)
    for x in B: cnt[pt_lines[x]]+=1
    lineset=np.zeros(N,bool); lineset[lines]=True
    for x in sorted(B,key=lambda z: -cnt[pt_lines[z]].min()):
        ls=pt_lines[x]; ls=ls[lineset[ls]]
        if (cnt[ls]>=2).all():
            cnt[pt_lines[x]]-=1; Bs.discard(x)
    return sorted(Bs)

def lines_patch(L,inR,lines,k,rng,pt_lines):
    N=L.shape[0]; q=L.shape[1]-1
    chosen=rng.choice(N,k,replace=False)
    B=set()
    for l in chosen:
        for x in L[l]:
            if inR[x]: B.add(x)
    blocked=np.zeros(N,bool)
    for x in B: blocked[pt_lines[x]]=True
    for l in lines:
        if not blocked[l]:
            pts=[x for x in L[l] if inR[x]]
            # greedy-ish: pick point on most unblocked lines
            x=max(pts,key=lambda z:(~blocked[pt_lines[z]]).sum())
            B.add(x); blocked[pt_lines[x]]=True
    return prune(L,sorted(B),lines,pt_lines)

def mip(L,R,lines,tl):
    idx=-np.ones(L.shape[0],int); idx[R]=np.arange(len(R))
    rows=[];cols=[]
    for i,l in enumerate(lines):
        pts=idx[L[l]]; pts=pts[pts>=0]
        rows+=[i]*len(pts); cols+=list(pts)
    A=csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(len(lines),len(R)))
    res=milp(c=np.ones(len(R)),constraints=LinearConstraint(A,lb=1,ub=np.inf),integrality=np.ones(len(R)),bounds=Bounds(0,1),options={"time_limit":tl,"disp":False})
    lp=milp(c=np.ones(len(R)),constraints=LinearConstraint(A,lb=1,ub=np.inf),bounds=Bounds(0,1))
    B=list(np.array(R)[np.nonzero(res.x>0.5)[0]]) if res.x is not None else None
    return res.fun, getattr(res,'mip_dual_bound',None), lp.fun, B

PROFR=None
def profile(L,B):
    N=L.shape[0]; s=np.zeros(N,bool); s[B]=True
    c=s[L].sum(1); r=PROFR[L].sum(1); o=np.argsort(-c)[:5]
    return c.max(), [f"{c[i]}/{r[i]}" for i in o]

if __name__=="__main__":
    qs=[int(x) for x in sys.argv[1].split(",")]; S=int(sys.argv[2]); tl=float(sys.argv[3]); dens=float(sys.argv[4]) if len(sys.argv)>4 else 0.5
    for q in qs:
        L=incidence(q); N=L.shape[0]
        pt_lines=[[] for _ in range(N)]
        for l in range(N):
            for x in L[l]: pt_lines[x].append(l)
        pt_lines=[np.array(v) for v in pt_lines]
        for s in range(S):
            rng=np.random.default_rng(7919*q+s)
            R=np.nonzero(rng.random(N)<dens)[0]
            inR,lines=setup(L,R); globals()['PROFR']=inR
            g=min(len(greedy(L,inR,lines,rng,pt_lines)) for _ in range(5))
            kbest=None; lp_best=10**9
            for k in range(1,int(2*math.log2(q))+2):
                v=min(len(lines_patch(L,inR,lines,k,rng,pt_lines)) for _ in range(3))
                if v<lp_best: lp_best,kbest=v,k
            out=f"q={q} dens={dens} s={s} |R|={len(R)} greedy={g} linespatch={lp_best}(k={kbest})"
            if tl>0:
                t=time.time(); ub,db,lpv,B=mip(L,R,lines,tl)
                mx,top=profile(L,B) if B else (None,None)
                out+=f" MIP={ub} dual={db:.1f} LP={lpv:.1f} maxline={mx} top={top} t={time.time()-t:.0f}"
            out+=f" | greedy/q={g/q:.2f} best/(q ln q)={min(g,lp_best,(ub if tl>0 and ub else 1e9))/(q*math.log(q)):.3f}"
            print(out,flush=True)
