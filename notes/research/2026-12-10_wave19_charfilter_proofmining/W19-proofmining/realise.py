import itertools,random
def type_lines(key):
    col,best=key
    m=len(col)
    names=['k%d'%i for i in range(m)]
    blocks=[set(int(x[1:]) for x in mem) for ln,mem in best if all(x.startswith('k') for x in mem)]
    return col,blocks
def find(key,lines,pl,S=None,n=None,tries=None):
    """find points x0..x_{m-1} realising the (frame-free) type; in-points in S, out-points not in S (if S given)."""
    col,blocks=type_lines(key); m=len(col)
    LS=[set(L) for L in lines]
    # required collinear blocks (size>=3) and all other triples non-collinear
    blk3=[b for b in blocks if len(b)>=3]
    def coll(a,b,c): return bool(set(pl[a])&set(pl[b])&set(pl[c]))
    Sset=set(S) if S is not None else None
    N=len(pl)
    def cands(i):
        if Sset is None: return list(range(N))
        return [x for x in range(N) if (x in Sset)==(col[i][0]=='i')]
    C=[cands(i) for i in range(m)]
    for c in C: random.shuffle(c)
    sol=[None]*m
    def consistent(j):
        x=sol[j]
        if x in sol[:j]: return False
        for a,b in itertools.combinations(range(j),2):
            want=any({a,b,j}<=bb for bb in blk3)
            if coll(sol[a],sol[b],x)!=want: return False
        return True
    cnt=[0]
    def rec(j):
        if j==m: return True
        for x in C[j]:
            cnt[0]+=1
            if tries and cnt[0]>tries: return False
            sol[j]=x
            if consistent(j) and rec(j+1): return True
        sol[j]=None; return False
    return list(sol) if rec(0) else None
