# CNF for reduced signed cap-C configurations, cases:
#  A: one hole at x=(0,0,1), all other values 0/1
#  B: holes at x=(0,0,1), x'=(1,0,0)
#  C: hole at x=(0,0,1), value-2 point y=(1,0,0), line xy of sum 1
#  Z: no defect (plain cap-C blocking set, for calibration)
import sys, time
sys.path.insert(0,'/home/user/erdos-1159/src')
from gen_cube import plane, CNF

def build(p, case, C=4, reduced=True, symbreak=True, sizes=None):
    pts, idx, lines = plane(p); N=len(pts)
    var={i:i+1 for i in range(N)}
    cnf=CNF(N)
    x=idx[(0,0,1)]
    val={}
    if case in 'ABC': val[x]=-1
    if case=='B': val[idx[(1,0,0)]]=-1
    if case=='C': val[idx[(1,0,0)]]=2
    for i in val: cnf.add([-var[i]])           # defect points are not in T
    onL=[[] for _ in range(N)]
    G=[];off=[]
    for j,L in enumerate(lines):
        for i in L: onL[i].append(j)
        o=sum(val.get(i,0) for i in L); off.append(o)
        lo,hi=max(0,1-o),C-o
        lits=[var[i] for i in L if i not in val]
        g=cnf.counter(lits,min(hi+1,len(lits)))
        G.append(g)
        if lo>=1: cnf.add([g[lo-1]])
        if hi+1<=len(lits): cnf.add([-g[hi]])
    def eq(j,k):  # literal for |T cap line j| == k
        g=G[j]; v=cnf.new()
        conds=[]
        if k>=1: conds.append(g[k-1])
        if k+1<=len(g): conds.append(-g[k])
        elif k+1<=len([i for i in lines[j] if i not in val]): raise Exception
        for c_ in conds: cnf.add([-v,c_])
        cnf.add([v]+[-c_ for c_ in conds])
        return v
    if reduced:
        tang={}; full={}
        for j in range(len(lines)):
            k=1-off[j]
            if k>=0: tang[j]=eq(j,k)
            k=C-off[j]
            if 0<=k<=len(G[j]): full[j]=eq(j,k)
        for i in range(N):
            if i in val:
                if val[i]==-1: cnf.add([full[j] for j in onL[i] if j in full])
                if val[i]==2: cnf.add([tang[j] for j in onL[i] if j in tang])
            else:
                cnf.add([-var[i]]+[tang[j] for j in onL[i] if j in tang])
    if symbreak and case in 'ABC':
        def lt(P,Q): return [j for j,L in enumerate(lines) if idx[P] in L and idx[Q] in L][0]
        thru=onL[x]
        if case=='A':
            lA,lB,lC=lt((0,0,1),(1,0,0)),lt((0,0,1),(0,1,0)),lt((0,0,1),(1,1,0))
            order=[lA,lB,lC]
            cnf.add([var[idx[(1,0,0)]]]); cnf.add([var[idx[(1,0,1)]]]); cnf.add([var[idx[(0,1,0)]]])
        else:
            lB,lC=lt((0,0,1),(0,1,0)),lt((0,0,1),(1,1,0))
            order=[lB,lC]
            cnf.add([var[idx[(0,1,0)]]]); cnf.add([var[idx[(0,1,1)]]])
        special=lt((0,0,1),(1,0,0)) if case!='A' else None
        # t(order[0])>=t(order[1])>=...>= t(other) for other lines thru x (excluding special)
        def geq(j1,j2):
            g1,g2=G[j1],G[j2]
            for k in range(len(g2)):
                if k<len(g1): cnf.add([-g2[k],g1[k]])
                else: cnf.add([-g2[k]])
        for u in range(len(order)-1): geq(order[u],order[u+1])
        for j in thru:
            if j in order or j==special: continue
            geq(order[-1],j)
    if sizes is not None:
        lits=[var[i] for i in range(N) if i not in val]
        g=cnf.counter(lits,sizes[1]+1)
        cnf.add([g[sizes[0]-1]]); cnf.add([-g[sizes[1]]])
    return cnf,pts,lines,val

def solve(p,case,solver='cadical195',tl=None,**kw):
    from pysat.solvers import Solver
    cnf,pts,lines,val=build(p,case,**kw)
    t=time.time()
    with Solver(name=solver,bootstrap_with=cnf.cl) as s:
        r=s.solve()
        mdl=s.get_model() if r else None
    dt=time.time()-t
    out=[p,case,kw,'SAT' if r else 'UNSAT',round(dt,1),'vars',cnf.n,'cls',len(cnf.cl)]
    if r:
        T=[i for i in range(len(pts)) if mdl[i]>0]
        sol={i:1 for i in T}; sol.update(val)
        ok=all(1<=sum(sol.get(i,0) for i in L)<=4 for L in lines)
        out+=['check',ok,'|T|',len(T),'M',sum(sol.values()),'T',[pts[i] for i in T]]
    print(*out,flush=True)
    return r
if __name__=="__main__":
    p=int(sys.argv[1]); case=sys.argv[2]
    solve(p,case)
