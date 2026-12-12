"""Independent check of a multiset of points in PG(2,p): every line sum in [1,C].
Does not use the K_r structure or the 1-D reduction: enumerates all p^2+p+1 lines.
usage: plane_check.py witness_file      (format: '# p C' header, then lines 'x y z m')
       plane_check.py --from-sol p r C 'c:w,c:w,...' vmask  [out_file]   (expand a solver line)"""
import sys
import numpy as np
VV = [(1,1,1),(0,1,1),(1,0,1),(1,1,0)]
def expand(p, r, wstr, vmask):
    v = next(VV[i] for i in range(4) if vmask >> i & 1)
    pts = {}
    for (x, y, z), m in zip([(1,0,0),(0,1,0),(0,0,1)], v):
        if m: pts[(x, y, z)] = m
    for t in wstr.split(','):
        c, w = map(int, t.split(':'))
        for x in range(1, p):
            key = (x, c*pow(x, r, p) % p, 1)
            pts[key] = pts.get(key, 0) + w
    return {k: m for k, m in pts.items() if m}
def lines(p):
    L = [(1, 0, 0)] + [(a, 1, 0) for a in range(p)] + [(a, b, 1) for a in range(p) for b in range(p)]
    return np.array(L, dtype=np.int64)
def check(p, C, pts):
    P = np.array(list(pts.keys()), dtype=np.int64); M = np.array(list(pts.values()), dtype=np.int64)
    Ls = lines(p); lo, hi = None, None; hist = {}
    for i in range(0, len(Ls), 4000):
        inc = (Ls[i:i+4000] @ P.T) % p == 0
        loads = inc.astype(np.int64) @ M
        for x, n in zip(*np.unique(loads, return_counts=True)): hist[int(x)] = hist.get(int(x), 0) + int(n)
    ok = min(hist) >= 1 and max(hist) <= C
    return ok, dict(sorted(hist.items()))
if __name__ == '__main__':
    if sys.argv[1] == '--from-sol':
        p, r, C = map(int, sys.argv[2:5]); pts = expand(p, r, sys.argv[5], int(sys.argv[6]))
        if len(sys.argv) > 7:
            with open(sys.argv[7], 'w') as f:
                f.write(f"# p {p} C {C}  (K_{r}-invariant signed multiset; columns x y z multiplicity)\n")
                for (x, y, z), m in sorted(pts.items()): f.write(f"{x} {y} {z} {m}\n")
    else:
        rows = [l.split() for l in open(sys.argv[1]) if l.strip()]
        p, C = int(rows[0][2]), int(rows[0][4])
        pts = {(int(a), int(b), int(c)): int(m) for a, b, c, m in rows[1:]}
    ok, hist = check(p, C, pts)
    neg = sum(1 for m in pts.values() if m < 0)
    print(f"p={p} C={C} points={len(pts)} negative-multiplicity points={neg} total mass={sum(pts.values())} "
          f"lines={sum(hist.values())} load histogram={hist} -> {'OK' if ok else 'FAIL'}")
