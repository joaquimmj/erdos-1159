from ind import *
import itertools
q=7; pts,idx,lines=plane(q)
vc={56:0,42:1,21:2,14:3,35:4,28:5,7:6}; pen=[0]+list(vc)
def test(sh,E):
    vs=[vc[j] for j in E if j in vc]; a,b=vs[0],vs[1]
    _,_,R=rows(q,sh,[(a,0,1),(a,1,1),(b,0,1)])
    R=[r for r in R if not (r[0].startswith('EL:') and int(r[0][3:]) not in E)]
    ok,S=solve(len(pts),R); return ok,S
ok,S=test('U3',[0,21,35]); print('U3 E={linf,x=2,x=4} model',sorted(S),'|S|',len(S))
print(' pencil loads',[len(S&set(lines[j])) for j in pen],' max offpencil',max(len(S&set(L)) for j,L in enumerate(lines) if j not in pen),'min',min(len(S&set(L)) for j,L in enumerate(lines) if j not in pen))
for sh in ('U2','U3'):
    res={}
    for E in itertools.combinations(pen,4):
        ok,_=test(sh,E); res[E]=ok
    print(sh,'4-subsets of EL: UNSAT count',sum(not v for v in res.values()),'of',len(res),flush=True)
    if any(not v for v in res.values()): print(' example UNSAT',[E for E,v in res.items() if not v][:5])
