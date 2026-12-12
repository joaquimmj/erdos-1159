# enumerate simple rank<=3 matroids (linear spaces: lines = maximal sets of >=3 collinear points) on n points up to iso
import itertools, json, sys
def canon(n,lines):
    best=None
    for perm in itertools.permutations(range(n)):
        L=tuple(sorted(tuple(sorted(perm[i] for i in l)) for l in lines))
        if best is None or L<best: best=L
    return best
def flats2(n,lines):
    # rank-2 flats: given lines plus pairs not covered
    cov=set()
    for l in lines:
        for a,b in itertools.combinations(l,2): cov.add((a,b))
    F=[tuple(l) for l in lines]+[(a,b) for a,b in itertools.combinations(range(n),2) if (a,b) not in cov]
    return F
def extensions(n,lines):
    F=flats2(n,lines); out=[]
    # choose set of pairwise disjoint flats for new point n
    def rec(i,chosen,used):
        if i==len(F):
            newlines=[l for l in lines if l not in [c for c in chosen]]
            nl=[tuple(l) for l in lines if tuple(l) not in chosen]+[tuple(c)+(n,) for c in chosen]
            out.append(nl); return
        rec(i+1,chosen,used)
        f=F[i]
        if not (set(f)&used): rec(i+1,chosen+[f],used|set(f))
    rec(0,[],set())
    return out
def rank3(n,lines):
    return not any(len(l)==n for l in lines) and n>=3
def enum(nmax):
    levels={1:{():[]}} ; res={}
    cur={canon(1,[]):[]}
    res[1]=[[]]
    for n in range(1,nmax):
        nxt={}
        for L in cur:
            for nl in extensions(n,[list(l) for l in L]):
                c=canon(n+1,nl)
                nxt[c]=1
        cur=nxt; res[n+1]=[list(map(list,c)) for c in cur]
        print(n+1,len(cur),file=sys.stderr)
    return res
if __name__=='__main__':
    nmax=int(sys.argv[1]); R=enum(nmax)
    json.dump({n:R[n] for n in R},open('matroids_upto%d.json'%nmax,'w'))
