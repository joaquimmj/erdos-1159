"""Independent checker: reads lines 'pts x,y,z;...' from stdin-files, recomputes all line loads in PG(2,p)
by brute force, prints size, max load, number of external lines, the load distribution, and window data.
Usage: python3 check.py p file"""
import sys, math
p = int(sys.argv[1])
for line in open(sys.argv[2]):
    if not line.startswith('pts'): continue
    S = set(tuple(map(int, t.split(','))) for t in line.split()[1].split(';'))
    P = [(x, y, 1) for x in range(p) for y in range(p)] + [(x, 1, 0) for x in range(p)] + [(1, 0, 0)]
    assert S <= set(P)
    dist = {}
    for L in P:
        n = sum(1 for v in S if (L[0]*v[0]+L[1]*v[1]+L[2]*v[2]) % p == 0)
        dist[n] = dist.get(n, 0)+1
    s = len(S); top = (4*p+5+math.sqrt(16*p+17))/2
    print(f"p={p} |S|={s} maxload={max(dist)} t0={dist.get(0,0)} dist={dict(sorted(dist.items()))} "
          f"s-2p={s-2*p} T1top={top:.2f} above_top={s>math.floor(top)}")
