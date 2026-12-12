import sys; from pg import *
def run(p,S):
    S=[norm(x,p) for x in S]; Ls=lines(p); Sset=set(S)
    cnt=[len(L&Sset) for L in Ls.values()]
    s=len(S); n=p
    print('p',p,'s',s,'min/max',min(cnt),max(cnt))
    D=-(s*s-(4*n+5)*s+4*(n*n+n+1))//2
    print('D',D,'t2+t3',sum(1 for c in cnt if c in(2,3)))
    # collinear triples
    idx={x:i for i,x in enumerate(S)}
    bad=set()
    for L in Ls.values():
        m=[idx[x] for x in L&Sset]
        for t in itertools.combinations(m,3): bad.add(frozenset(t))
    # max arc by DFS
    best=[0]
    def dfs(cur,cands):
        if len(cur)+len(cands)<=best[0]: return
        if not cands:
            best[0]=max(best[0],len(cur)); return
        v=cands[0]
        nc=[w for w in cands[1:] if all(frozenset((a,v,w)) not in bad for a in cur)] 
        # ensure new pairs with v ok: need w not collinear with v and any a in cur
        dfs(cur+[v],nc)
        dfs(cur,cands[1:])
    dfs([],list(range(s)))
    a=best[0]
    print('max arc',a,'bound expr',6*a*a-(2*s+4)*a-8*D,'<=0?')
for fn,p in [('/home/user/erdos-1159/results/q7_cap4.txt',7),('/home/user/erdos-1159/results/q11_cap4.txt',11)]:
    run(p,load(fn))
