import itertools
def cover_number(K, lines_set, pl):
    """min number of lines covering the point set K (K small)"""
    K=list(K)
    if len(K)<=1: return len(K)
    cand=set()
    for a,b in itertools.combinations(K,2):
        cand.add((set(pl[a])&set(pl[b])).pop())
    cand=[l for l in cand]
    for r in range(1,len(K)+1):
        # lines through >=2 pts plus singletons
        for comb in itertools.combinations(cand,min(r,len(cand))):
            cov=set()
            for l in comb: cov|=(lines_set[l]&set(K))
            rest=len(set(K)-cov)
            if len(comb)+rest<=r: return r
    return len(K)
