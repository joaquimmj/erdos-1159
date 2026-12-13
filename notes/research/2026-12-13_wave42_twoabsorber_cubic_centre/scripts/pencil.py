"""Pencil statistic of solved sets (primes only).
nu(S) = min over all points P of #{lines l through P with |l cap S| >= 4}.
Column shapes (CUBIC, FREE3, RANDF) force nu(S) <= 1 when V = (0:1:0) is not in S (vertical lines carry <= 3
points; only l_inf can be heavy), and nu(S) <= q+1 trivially otherwise (vertical loads <= 4).
Also reports the load histogram of the pencil at V.
usage: python3 scripts/pencil.py data/sols.txt"""
import sys
from collections import Counter, defaultdict


def geom(q):
    N = q * q + q + 1
    thr = [[] for _ in range(N)]
    for x in range(q):
        for y in range(q):
            P = x * q + y
            thr[P] = [m * q + (y - m * x) % q for m in range(q)] + [q * q + x]
    for m in range(q):
        thr[q * q + m] = [m * q + b for b in range(q)] + [q * q + q]
    thr[q * q + q] = [q * q + c for c in range(q)] + [q * q + q]
    return thr


G = {}
rows = defaultdict(list)
for row in open(sys.argv[1]):
    if not row.startswith("q="):
        continue
    head, pts = row.split("pts:")
    kv = dict(t.split("=") for t in head.split())
    q, mode, C = int(kv["q"]), int(kv["mode"]), int(kv["C"])
    if q in (9, 27) or q < 29:
        continue
    if q not in G:
        G[q] = geom(q)
    thr = G[q]
    ids = set(map(int, pts.split()))
    load = Counter()
    for P in ids:
        for l in thr[P]:
            load[l] += 1
    # nu(S) = min over points P of the number of lines through P with load >= 4
    mu = min(sum(1 for l in thr[P] if load[l] >= 4) for P in range(len(thr)))
    V = q * q + q
    hv = Counter(load[l] for l in thr[V])
    rows[(q, C, mode)].append((mu, len(ids), dict(sorted(hv.items()))))
for k in sorted(rows):
    q, C, mode = k
    mus = [r[0] for r in rows[k]]
    print(f"q={q} C={C} mode={mode} n={len(mus)} nu values {sorted(mus)} sizes {sorted(r[1] for r in rows[k])} V-pencil e.g. {rows[k][0][2]}")
