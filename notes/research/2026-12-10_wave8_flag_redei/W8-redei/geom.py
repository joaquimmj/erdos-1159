import random, itertools
def pts(p):
    P=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
    return P
def lines_of(p):
    P=pts(p); idx={v:i for i,v in enumerate(P)}
    L=[[i for i,v in enumerate(P) if (v[0]*l[0]+v[1]*l[1]+v[2]*l[2])%p==0] for l in P]
    return P,L
def search(p,C,tries=200000,seed=0,target=None):
    """local search for a blocking set with all loads in [1,C]"""
    rnd=random.Random(seed)
    P,L=lines_of(p); N=len(P)
    on=[[] for _ in range(N)]
    for li,l in enumerate(L):
        for x in l: on[x].append(li)
    S=set(rnd.sample(range(N),target or 2*p))
    load=[sum(1 for x in l if x in S) for l in L]
    def cost(load): return sum(1 for v in load if v==0)+sum(v-C for v in load if v>C)
    c=cost(load)
    for it in range(tries):
        if c==0: break
        # pick a bad line
        bad=[li for li in range(N) if load[li]==0 or load[li]>C]
        li=rnd.choice(bad)
        if load[li]==0:
            x=rnd.choice(L[li]); add=True
        else:
            x=rnd.choice([y for y in L[li] if y in S]); add=False
        # also try a swap move
        d=1 if add else -1
        newc=c
        for lj in on[x]:
            o=load[lj]; n=o+d
            newc+= ((n==0)-(o==0)) + (max(n-C,0)-max(o-C,0))
        if newc<=c or rnd.random()<0.1:
            for lj in on[x]: load[lj]+=d
            if add: S.add(x)
            else: S.discard(x)
            c=newc
    return (S if c==0 else None), P, L
def minimalize(S,L,on,rnd):
    S=set(S)
    load={}
    changed=True
    order=list(S); rnd.shuffle(order)
    loadv=[sum(1 for x in l if x in S) for l in L]
    for x in order:
        if all(loadv[lj]>=2 for lj in on[x]):
            S.discard(x)
            for lj in on[x]: loadv[lj]-=1
    return S
