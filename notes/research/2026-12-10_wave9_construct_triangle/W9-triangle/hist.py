# Two-off-point layer (line histograms + off/off pair identities) on top of the flag model, x and z fixed.
import sys, itertools, time, json
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave8_flag_redei/W8-flag')
from flag import Flag, tvec, TYPES
from collections import Counter, defaultdict
from ortools.sat.python import cp_model
d=lambda u,v:1 if u==v else 0
def build(q,s,t3,x,z,star=True,pairs=True,perline=True,witness=None):
    t=tvec(q,s,t3); F=Flag(q,s,t,star=star)
    if x is not None:
        for a in F.Pin: F.eq({F.X[a]:1},x.get(a,0),('xfix',a))
    if z is not None:
        for b in F.Pout: F.eq({F.Z[b]:1},z.get(b,0),('zfix',b))
    zz=z if z is not None else {b:F.N-s for b in F.Pout}
    H={}  # (i,M) -> list of (Hcounter, var)
    if perline:
        for i in TYPES:
            offs=[b for b in F.Pout if b[i-1]>=1 and zz.get(b,0)>0]
            for (M,c) in F.Ms[i]:
                o=q+1-i; lst=[]
                for comb in itertools.combinations_with_replacement(range(len(offs)),o):
                    cnt=Counter(offs[k] for k in comb)
                    if any(cnt[b]>zz[b] for b in cnt): continue
                    if all(sum((b[j-1]-d(i,j))*n for b,n in cnt.items())==c[j-1] for j in TYPES):
                        lst.append(cnt)
                hv=[]
                for k,cnt in enumerate(lst):
                    v=F.var(('h',i,M,k)); hv.append((cnt,v))
                H[i,M]=hv
                F.eq({**{v:1 for _,v in hv}, F.W[i,M]:-1},0,('h0',i,M))
                for b in F.Pout:
                    if (i,M,b) in F.U:
                        row={v:cnt[b] for cnt,v in hv if cnt[b]}; row[F.U[i,M,b]]=-1
                        F.eq(row,0,('hu',i,M,b))
                    else:
                        assert all(cnt[b]==0 for cnt,_ in hv)
        if pairs and z is not None:
            Pz=[b for b in F.Pout if z.get(b,0)]
            for b1,b2 in itertools.combinations_with_replacement(Pz,2):
                row=defaultdict(int)
                for key,hv in H.items():
                    for cnt,v in hv:
                        c=cnt[b1]*(cnt[b2]-d(b1,b2))
                        if c: row[v]+=c
                F.eq(row,z[b1]*(z[b2]-d(b1,b2)),('OO',b1,b2))
    return F,H
def cpsolve(F,tl=600,extra=None):
    m=cp_model.CpModel(); V={}
    for k,name in enumerate(F.vars):
        ub=F.ub[k]; V[name]=m.NewIntVar(0,int(ub) if ub is not None else 10**6,str(k))
    for row,rhs,tag in F.eqs:
        m.Add(sum(c*V[v] for v,c in row.items())==rhs)
    if extra: extra(m,V)
    sv=cp_model.CpSolver(); sv.parameters.num_workers=2; sv.parameters.max_time_in_seconds=tl
    r=sv.Solve(m); st=sv.StatusName(r)
    sol={n:sv.Value(V[n]) for n in F.vars if sv.Value(V[n])} if r in (cp_model.OPTIMAL,cp_model.FEASIBLE) else None
    return st,sol,sv.WallTime()
if __name__=='__main__':
    x={(4,3,0,5):6,(5,1,1,5):12,(6,0,0,6):1}
    z={(5,7,0,0):3,(8,2,1,1):24,(9,0,2,1):6,(9,1,0,2):81}
    for pairs in (False,True):
        F,H=build(11,19,4,x,z,star=True,pairs=pairs)
        print('pairs',pairs,'nvars',len(F.vars),'neq',len(F.eqs),{k:len(v) for k,v in H.items()},flush=True)
        st,sol,tm=cpsolve(F); print(st,tm,flush=True)
        if sol: json.dump({str(k):v for k,v in sol.items()},open(f'hist_pairs{int(pairs)}.json','w'))
