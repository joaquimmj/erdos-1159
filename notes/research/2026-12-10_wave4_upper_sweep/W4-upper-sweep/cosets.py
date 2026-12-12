# For each prime p and each divisor m of N: distribution of planar difference set D mod m.
# The subgroup of Z_N of index m (and each of its cosets) is a blocking set iff D meets all classes mod m; cap = max class count.
import sys
from singer import singer
from collections import Counter
for p in map(int, sys.argv[1:]):
    N, D = singer(p)
    res = []
    for m in range(2, N):
        if N % m: continue
        c = Counter(d % m for d in D)
        mn = min(c.get(r, 0) for r in range(m)); mx = max(c.values())
        if mn >= 1: res.append(f"m={m}(|S|={N//m},cap={mx})")
    print(p, N, ' '.join(res) if res else '-', flush=True)
