# independent check of a base OPB: lines form a projective plane of order q, rows correct, units form a frame
import sys, itertools
fn,q,C,sb=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
rows=[]
for l in open(fn):
    if l.startswith('*') or not l.strip(): continue
    toks=l.replace(';','').split()
    rhs=int(toks[toks.index('>=')+1]); t=toks[:toks.index('>=')]
    rows.append(([(int(t[i]),int(t[i+1][1:])) for i in range(0,len(t),2)],rhs))
N=q*q+q+1
nl=N
assert len(rows)==2*nl+sb, len(rows)
lines=[]
for i in range(nl):
    a,b=rows[2*i],rows[2*i+1]
    assert all(c==1 for c,_ in a[0]) and a[1]==1
    assert all(c==-1 for c,_ in b[0]) and b[1]==-C
    s=frozenset(v for _,v in a[0]); assert s==frozenset(v for _,v in b[0]) and len(s)==q+1
    lines.append(s)
assert len(set(lines))==N
for A,B in itertools.combinations(lines,2): assert len(A&B)==1
for P in range(1,N+1): assert sum(P in L for L in lines)==q+1
units=[r[0][0][1] for r in rows[2*nl:]]
for r in rows[2*nl:]: assert r[0][0][0]==1 and r[1]==1 and len(r[0])==1
for T in itertools.combinations(units,3):
    assert not any(set(T)<=L for L in lines), T
print("OK plane of order",q,"lines",nl,"units",units,"(no 3 collinear)")
