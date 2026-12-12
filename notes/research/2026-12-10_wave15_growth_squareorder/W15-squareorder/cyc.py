import pg, random, sys, math, time, json
from collections import Counter
Q=int(sys.argv[1]); C=int(sys.argv[2]); dmin,dmax=int(sys.argv[3]),int(sys.argv[4]); tl=float(sys.argv[5]); budget=float(sys.argv[6]); seed=int(sys.argv[7])
random.seed(seed)
P=pg.Plane(Q); F=P.F; N=P.N
def porder(g):
    seen=[False]*N; o=1
    for x in range(N):
        if not seen[x]:
            l=0;y=x
            while not seen[y]: seen[y]=True;y=g[y];l+=1
            o=o*l//math.gcd(o,l)
    return o
def ppow(g,k):
    r=list(range(N))
    b=g[:]
    while k:
        if k&1: r=[b[x] for x in r]
        b=[b[x] for x in b]; k>>=1
    return r
tried=Counter(); T0=time.time()
log=open(f'cyc_Q{Q}_C{C}_s{seed}.log','a')
while time.time()-T0<budget:
    M=[[random.randrange(Q) for _ in range(3)] for _ in range(3)]
    fr=random.choice([0,0,1]) if F.e>1 else 0
    try: g=P.perm(M,fr)
    except Exception: continue
    if len(set(g))<N: continue
    o=porder(g)
    ds=[d for d in range(dmin,dmax+1) if o%d==0]
    if not ds: continue
    d=random.choice(ds); h=ppow(g,o//d)
    orb,no=pg.orbits(N,[h])
    sig=(d,fr%2,tuple(sorted(Counter(Counter(orb).values()).items())))
    if tried[sig]>=2: continue
    tried[sig]+=1
    st,S=pg.solve(P,orb,no,C,tl)
    msg=f'{sig} orbits={no} {st} size={len(S) if S else None}'
    print(msg,flush=True); log.write(msg+'\n'); log.flush()
    if S:
        cs=pg.caps(P,S); assert min(cs)>=1 and max(cs)<=C
        open(f'wit_coord_Q{Q}_C{C}_{seed}_{len(S)}.json','w').write(json.dumps({'Q':Q,'C':C,'S':[P.pts[x] for x in S],'M':M,'fr':fr,'d':d}))
