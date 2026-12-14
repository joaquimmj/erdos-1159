from ind import *
import itertools
q=7; pts,idx,lines=plane(q)
vc={56:0,42:1,21:2,14:3,35:4,28:5,7:6}; pen=[0]+list(vc)
def test(sh,E):
    vs=[vc[j] for j in E if j in vc]; a,b=vs[0],vs[1]
    _,_,R=rows(q,sh,[(a,0,1),(a,1,1),(b,0,1)])
    R=[r for r in R if not (r[0].startswith('EL:') and int(r[0][3:]) not in E)]
    return solve(len(pts),R)[0]
for sh in ('U2','U3'):
    r=[test(sh,E) for E in itertools.combinations(pen,3)]
    print(sh,'3-subsets UNSAT',sum(not x for x in r),'of',len(r),flush=True)
U=[(0,0,1),(0,1,1),(1,0,1)]
pen=set(pen)
for sh in ('U2','U3'):
    satL=[];t=time.time()
    for L in range(len(lines)):
        if L in pen: continue
        _,_,R=rows(q,sh,U,override={f'UB:{L}':(f'UB:{L}',lines[L],'<=',5)})
        ok,S=solve(len(pts),R)
        if ok: satL.append((L,len(S&set(lines[L]))))
    print(sh,'relax UB->5 all 49 lines (with units): SAT lines',satL,round(time.time()-t),'s',flush=True)
