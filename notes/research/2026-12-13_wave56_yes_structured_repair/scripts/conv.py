#!/usr/bin/env python3
"""conv.py tosinger p coordfile out     : witness (x y z per line) -> Singer indices
   conv.py tocoords p idxfile out        : Singer indices -> x y z
   conv.py truncate p idxfile F out      : remove points (greedy) until no line has load >= F (cap F-1 skeleton)
Uses data/pg<p>.coords and data/pg<p>.D (relative to this script's directory)."""
import sys, os
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x:
            inv = pow(x, -1, p); return tuple(y * inv % p for y in v)
def readidx(f):
    return [int(l.split()[0]) for l in open(f) if l.strip() and not l.startswith("#")]
def main():
    mode, p = sys.argv[1], int(sys.argv[2])
    coords = [tuple(map(int, l.split())) for l in open(os.path.join(here, f"pg{p}.coords"))]
    if mode == "tosinger":
        idx = {c: i for i, c in enumerate(coords)}
        pts = [norm(list(map(int, l.split()[:3])), p) for l in open(sys.argv[3]) if l.strip() and not l.startswith("#")]
        out = sorted(idx[c] for c in set(pts))
        open(sys.argv[4], "w").write("# from %s\n" % os.path.basename(sys.argv[3]) + "".join("%d\n" % i for i in out))
        print("points", len(out))
    elif mode == "tocoords":
        S = readidx(sys.argv[3])
        open(sys.argv[4], "w").write("".join("%d %d %d\n" % coords[i] for i in S))
    elif mode == "truncate":
        F = int(sys.argv[4])
        l = open(os.path.join(here, f"pg{p}.D")).read().split(); N = int(l[0]); D = list(map(int, l[2:]))
        S = set(readidx(sys.argv[3]))
        ld = [0] * N
        for x in S:
            for d in D: ld[(x - d) % N] += 1
        removed = 0
        while True:
            hot = {j for j in range(N) if ld[j] >= F}
            if not hot: break
            # remove the point on most hot lines, tie-break: fewest lines it would empty
            best = None
            for x in S:
                h = sum(1 for d in D if (x - d) % N in hot)
                if h:
                    e = sum(1 for d in D if ld[(x - d) % N] == 1)
                    key = (h, -e)
                    if best is None or key > best[0]: best = (key, x)
            x = best[1]; S.remove(x); removed += 1
            for d in D: ld[(x - d) % N] -= 1
        empty = sum(1 for v in ld if v == 0)
        open(sys.argv[5], "w").write("# truncated %s to cap %d: removed %d empty %d\n" % (os.path.basename(sys.argv[3]), F - 1, removed, empty) + "".join("%d\n" % i for i in sorted(S)))
        print("removed", removed, "size", len(S), "empty lines", empty, "maxload", max(ld))
main()
