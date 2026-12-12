#!/usr/bin/env python3
"""Independent line-load checker for the witnesses in witnesses/.

Each witness file: a header line "# PLANE C" followed by point indices (whitespace separated).
The plane is rebuilt with planes.build (the construction only; no search code is imported), the
projective-plane axioms are re-checked exactly (for N > 7000: the spread property, which is equivalent),
and the load of every line is recomputed here.

usage: python3 check_witness.py witnesses/*.txt
"""
import sys
import planes


def check(path):
    txt = open(path).read().split("\n")
    head = txt[0].split()
    assert head[0] == "#"
    name, C = head[1], int(head[2])
    pts = [int(t) for line in txt[1:] if not line.startswith("#") for t in line.split()]
    lines = planes.build(name)
    N = len(lines)
    if N <= 7000:
        n, ok = planes.axioms(lines)
    else:  # exact pair counting needs N^2 memory; check the spread instead (translation planes only)
        F, comps = planes.spread_of(name)
        n, ok = F.q, planes.spread_check(F, comps)
        assert N == n * n + n + 1 and all(len(L) == n + 1 for L in lines)
    assert ok, "axioms fail"
    assert len(set(pts)) == len(pts), "duplicate points"
    assert all(0 <= p < N for p in pts)
    S = set(pts)
    loads = [sum(1 for p in L if p in S) for L in lines]
    hist = {k: loads.count(k) for k in sorted(set(loads))}
    good = min(loads) >= 1 and max(loads) <= C
    print("%-34s %-8s n=%-3d |S|=%-4d min=%d max=%d hist=%s %s" % (
        path.split("/")[-1], name, n, len(S), min(loads), max(loads), hist, "OK" if good else "FAIL"))
    return good


if __name__ == "__main__":
    res = [check(p) for p in sys.argv[1:]]
    sys.exit(0 if all(res) else 1)
