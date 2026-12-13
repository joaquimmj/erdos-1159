import numpy as np, random, itertools
random.seed(1)
def setup(p):
    pts=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    pid={P:i for i,P in enumerate(pts)}; P=np.array(pts)
    inc=np.array([((P@np.array(L))%p==0) for L in pts])
    return pts,pid,inc
def norm(P,p):
    for i in (2,1,0):
        if P[i]%p:
            inv=pow(P[i],-1,p); return tuple((c*inv)%p for c in P)
def group(p,s,t,e):
    g=[a for a in range(2,p) if len({pow(a,k,p) for k in range(p-1)})==p-1][0]
    return [pow(g,e*k,p) for k in range((p-1)//e)]
def act(P,a,s,t,p): return norm((P[0]*pow(a,s,p),P[1]*pow(a,t,p),P[2]),p)
def orbits(pts,pid,Hs,s,t,p):
    seen=set(); orbs=[]
    for i,P in enumerate(pts):
        if i in seen: continue
        O={pid[act(P,a,s,t,p)] for a in Hs}; seen|=O; orbs.append(sorted(O))
    return orbs
def energy(S,pts,pid,Hs,s,t,p):
    Sset=set(S); return np.mean([len(Sset & {pid[act(pts[i],a,s,t,p)] for i in S}) for a in Hs])/len(S)
def d1(S,orbs):
    Sset=set(S); return sum(min(len(Sset&set(O)),len(O)-len(Sset&set(O))) for O in orbs)
viol=0
for p in (7,11,13):
    pts,pid,inc=setup(p)
    for (s,t) in [(1,2),(1,3),(2,3)]:
        for e in [d for d in range(1,p) if (p-1)%d==0][:3]:
            Hs=group(p,s,t,e); orbs=orbits(pts,pid,Hs,s,t,p)
            for trial in range(30):
                # random set, sometimes near-invariant
                if trial%2: S=random.sample(range(len(pts)),random.randint(3,3*p))
                else:
                    S=set().union(*[set(O) for O in random.sample(orbs,4)]);
                    S=list(S ^ set(random.sample(range(len(pts)),random.randint(0,p))))
                    if not S: continue
                E=energy(S,pts,pid,Hs,s,t,p); d=d1(S,orbs); n=len(S)
                if not (n*(1-E)-1e-9<=d<=4*n*(1-E)+1e-9): viol+=1; print('L1 viol',p,s,t,e,n,E,d)
print('L1 violations',viol)
# R3: (1..c)-set plus one orbit at p=7,11: take S1 = line-union? use a known small (1..c)-set: union of 2 lines is (1..p+1). Instead use random search for a (1..c)-set? use full conic+tangent? Simple: S1 = conic x^2=yz plus its... just test orbit load bound <= t and E bound with S1 = a line (1..p+1) not useful.
for p in (11,13,17,19):
    pts,pid,inc=setup(p)
    for (s,t,e) in [(1,2,1),(1,3,1),(1,3,2),(2,5,1),(1,4,2)]:
        if (p-1)%e: continue
        Hs=group(p,s,t,e); orbs=orbits(pts,pid,Hs,s,t,p)
        torb=[O for O in orbs if all(pts[i][0]%p and pts[i][1]%p and pts[i][2]%p for i in O)]
        mx=0
        for O in torb:
            v=np.zeros(len(pts),int); v[O]=1; mx=max(mx,(inc.astype(int)@v).max())
        print('p',p,'H',(s,t,e),'max line meets torus orbit',mx,'<= t',mx<=t)
