# Independent verification: (1) D is a planar difference set mod N; (2) build PG(2,Q) by coordinates over GF(Q)
# (pg.GF, independent of singer.py), find a Singer cycle g, label points g^i(P0), find affinity i->t*i+s mapping
# the D-plane onto the coordinate plane, map S and recount intersections with coordinate lines.
import sys, random, math, pg
Q=int(sys.argv[1]); wf=sys.argv[2]
D=list(map(int,open(f'D{Q}.txt').read().split())); N=Q*Q+Q+1
S=list(map(int,open(wf).read().split()))
diff=[0]*N
for a in D:
    for b in D:
        if a!=b: diff[(a-b)%N]+=1
assert all(diff[x]==1 for x in range(1,N)), 'not planar'
P=pg.Plane(Q); F=P.F
# sanity: coordinate plane axioms (each pair of lines meets in exactly one point) on sample
Ls=[set(L) for L in P.lines]
for _ in range(2000):
    a,b=random.sample(range(N),2); assert len(Ls[a]&Ls[b])==1
random.seed(1)
while True:
    M=[[0,0,random.randrange(Q)],[1,0,random.randrange(Q)],[0,1,random.randrange(Q)]]
    if M[0][2]==0: continue
    g=P.perm(M)
    x=0;l=0
    while True:
        x=g[x];l+=1
        if x==0: break
    if l==N: break
lab=[0]*N; x=0
for i in range(N): lab[i]=x; x=g[x]
inv={v:i for i,v in enumerate(lab)}
Dp=sorted(inv[y] for y in P.lines[0])
Dps=set(Dp)
found=None
for t in range(1,N):
    if math.gcd(t,N)!=1: continue
    tD=[(t*d)%N for d in D]
    for s in [(Dp[0]-tD[0])%N]:
        pass
    # translate: tD + s == Dp ; try all s aligning tD[0] to each element of Dp
    for y in Dp:
        s=(y-tD[0])%N
        if all(((v+s)%N) in Dps for v in tD): found=(t,s);break
    if found: break
assert found, 'no affinity'
t,s=found
# point i of D-plane -> coordinate point lab[(t*i+s')]; lines D+j map to tD+tj+s; points map i->t*i (+ s on lines)
# Use point map i -> t*i + 0 and lines D+j -> tD + t j ; tD = Dp - s, so line D+j maps to Dp + (t j - s): a coordinate line orbit.
Sc=set(lab[(t*i)%N] for i in S)
cs=[len(L&Sc) for L in Ls]
print('Q',Q,'|S|',len(Sc),'min',min(cs),'max',max(cs),'spectrum',{k:cs.count(k) for k in sorted(set(cs))}, 'affinity',found)
