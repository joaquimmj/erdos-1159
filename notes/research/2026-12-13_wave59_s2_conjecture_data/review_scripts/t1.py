from ind import *
import collections
def rep(name,F,S,ks=(3,)):
    n=len(S); ll=loads(F,S); out={'name':name,'n':n,'loads':dict(collections.Counter(ll))}
    for k in ks:
        rows=rich(F,S,k); M=mat(rows,n); rq=rank_mod(M,1000003)
        out[f'k{k}']=dict(lines=len(rows),rQ=rq,defects={l:rq-rank_mod(M,l) for l in (2,3,5,7,11,13) if rq-rank_mod(M,l)})
        G=M.T@M; out[f'k{k}']['gram_diag']=sorted(set(np.diag(G))); off=G-np.diag(np.diag(G)); out[f'k{k}']['gram_off']=sorted(set(off[~np.eye(n,dtype=bool)]))
    print(json.dumps(out,default=int))
KSZT=[(1,0,0),(1,0,1),(1,1,0),(1,1,8),(1,2,1),(1,2,2),(1,3,9),(1,3,10),(1,4,6),(1,4,9),(1,6,4),(1,6,8),(1,8,2),(1,8,6),(1,9,4),(1,9,10),(0,1,0),(0,1,1),(0,0,1)]
F=GF(11); rep('KSzT',F,KSZT)
F9=GF(3,2)
sub=[F9.idx[(a,0)] for a in range(3)]
assert all(F9.mul(a,b) in sub for a in sub for b in sub)
P9=points(F9)
baer=[P for P in P9 if all(c in sub for c in P)]
rep('baer9',F9,baer,(3,4))
uni=[P for P in P9 if F9.add(F9.add(F9.pw(P[0],4),F9.pw(P[1],4)),F9.pw(P[2],4))==0]
rep('unital9',F9,uni,(3,4))
F27=GF(3,3)
core=[(1,x,F27.pw(x,3)) for x in range(27)]  # affine (x,x^3) as (1,x,y)
rep('core27',F27,core)
G=sorted(set([(1,x,F27.pw(x,3)) for x in range(27)]+[(1,x,F27.neg(F27.pw(x,3))) for x in range(27)]))
best=None
for ideal in [(0,1,m) for m in range(27)]+[(0,0,1)]:
    S=G+[ideal]; ll=loads(F27,S)
    if min(ll)>=1 and (best is None or max(ll)<best[0]): best=(max(ll),S,ideal)
print('twograph',len(G),best[0],best[2])
rep('twograph27',F27,best[1],(3,4))
