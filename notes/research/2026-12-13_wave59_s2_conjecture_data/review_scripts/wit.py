import sys
sys.path.insert(0,'../../../../notes/research/2026-12-12_wave25_nondesarguesian')
import planes
W='../../../../notes/research/2026-12-12_wave25_nondesarguesian/witnesses/'
def g(y): return (0 if y%3==1 else 1) + (y-1)*(y-4)//2
for name,fn in [('PG16','PG16_c4'),('PG27','PG27_c4'),('PG25','PG25_c5')]:
    lines=[frozenset(L) for L in planes.build(name)]
    N=len(lines); n=len(next(iter(lines)))-1
    # axiom: any two lines meet in exactly 1 point (pairwise)
    import itertools
    ok=all(len(a&b)==1 for a,b in itertools.combinations(lines,2))
    pts=set().union(*lines)
    S=set()
    for ln in open(W+fn+'.txt'):
        if ln.startswith('#') or not ln.strip(): continue
        S|=set(map(int,ln.split()))
    assert S<=pts
    h={}
    for L in lines: y=len(S&L); h[y]=h.get(y,0)+1
    print(name,n,N,len(pts),'pairwise-meet-once',ok,len(S),sum(g(y)*c for y,c in h.items()),sorted(h.items()))
