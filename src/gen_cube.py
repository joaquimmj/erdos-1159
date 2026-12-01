#!/usr/bin/env python3
"""Counting-strengthened cubes for "does PG(2,p) have a blocking set with every line meeting it in 1..4 points?"

usage: python3 src/gen_cube.py p k s [--drop pt,t4] [--l1 t] [--l2 a,b,c] [--p0 m1,..] > cube.cnf   (C = 4 is fixed)
       python3 src/gen_cube.py p --list               (print the (k,s) cases that survive counting)

Mathematics (proofs in ENCODING.md):
 (A) Any cap-4 blocking set contains an inclusion-minimal one, which is still cap-4; every point of a
     minimal blocking set lies on a tangent line. So WLOG S is minimal.
 (B) Let t_i = #lines meeting S in i points. Then sum t_i = N, sum i t_i = (p+1)s, sum i(i-1) t_i = s(s-1).
     For p=13 every integer solution has t_4 >= 29, hence sum_{P in S} f(P) = 4 t_4 > 5s, where
     f(P) = #4-secants through P. Let k = max f(P) >= 6.
 (C) Choose P0 in S with f(P0) = k and a tangent L0 at P0. Normalise with projectivities (each fixes
     what came before): P0=(0,0,1), L0={x=0}; L1={y=0} a 4-secant through P0; Q1=(1,0,0) in S on L1;
     M1={z=0} tangent at Q1; L2={y=x} another 4-secant through P0 (k>=2); R=(1,0,1) in S on L1.
 (D) Then: exactly k 4-secants through P0; every point of S lies on <= k 4-secants (k is the max) and
     on >= s-27 of them (count the s-1 further points along the p+1 lines through it: a tangent,
     j lines with 3, the rest <= 2); |S| = s; t_4 in the window allowed by (B) and 4 t_4 <= k s.
Variables 1..N are the points in sorted normalised order (same as gen_cnf.py and verify.py).
"""
import itertools, sys

def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x:
            inv = pow(x, -1, p)
            return tuple(y * inv % p for y in v)

def plane(p):
    pts = sorted({norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v)})
    idx = {P: i for i, P in enumerate(pts)}
    lines = [[idx[P] for P in pts if sum(a * b for a, b in zip(L, P)) % p == 0] for L in pts]
    return pts, idx, lines

def t_solutions(p, s, C=4):
    """all (t1..t4) nonnegative integers meeting the three count identities"""
    N = p * p + p + 1
    out = []
    for t4 in range(N + 1):
        for t3 in range(N + 1 - t4):
            r = s * (s - 1) - 6 * t3 - 12 * t4
            if r < 0 or r % 2:
                continue
            t2 = r // 2
            t1 = N - t2 - t3 - t4
            if t1 >= 0 and t1 + 2 * t2 + 3 * t3 + 4 * t4 == (p + 1) * s:
                out.append((t1, t2, t3, t4))
    return out

def cases(p):
    """surviving (k, s, t4min, t4max)"""
    res = []
    for s in range(1, p * p + p + 2):
        sol = t_solutions(p, s)
        if not sol:
            continue
        for k in range(1, p + 1):
            if 1 + 3 * k > s or s > 1 + 3 * k + 2 * (p - k):
                continue
            ok = [t[3] for t in sol if 4 * t[3] <= k * s]
            if ok:
                res.append((k, s, min(ok), max(ok)))
    return res

class CNF:
    def __init__(self, n):
        self.n, self.cl = n, []
    def new(self):
        self.n += 1
        return self.n
    def add(self, c):
        self.cl.append(list(c))
    def counter(self, lits, K):
        """returns g[1..K] (list index j-1) with g_j <-> (sum lits >= j), full equivalence (Sinz-style)."""
        prev = None  # prev[j] for prefix
        for i, x in enumerate(lits):
            cur = []
            for j in range(1, K + 1):
                if j > i + 1:
                    v = self.new(); self.add([-v]); cur.append(v); continue
                v = self.new()
                a = prev[j - 1] if (prev is not None and j <= i) else None      # >= j among first i
                b = prev[j - 2] if (prev is not None and j >= 2) else None      # >= j-1 among first i
                # v <-> a OR (x AND (j==1 or b))
                if a is not None:
                    self.add([-a, v])
                if j == 1:
                    self.add([-x, v])
                    self.add([-v, x] + ([a] if a is not None else []))
                else:
                    self.add([-x, -b, v])
                    self.add([-v, b] + ([a] if a is not None else []))
                    self.add([-v, x] + ([a] if a is not None else []))
                cur.append(v)
            prev = cur
        return prev

def build(p, k, s, t4min, t4max, C=4, drop=(), l1=None, l2=None, p0=None):
    """drop: subset of {'pt', 't4', 'size'} -- omit those (implied, redundant) constraint groups.
    l1: if given, the 4th point of S on L1 is (1,0,l1) (split of ENCODING.md section 8).
    l2: if given, a set of 3 values z: S ∩ L2 = {P0} ∪ {(1,1,z) : z in l2} (ENCODING.md section 9).
    p0: if given, a set of k-2 values mu in 2..p-1: the 4-secants through P0 are exactly L1, L2 and
        the lines y = mu x, mu in p0 (ENCODING.md section 10)."""
    pts, idx, lines = plane(p)
    N = len(pts)
    cnf = CNF(N)
    X = lambda i: i + 1
    y = {}
    for li, L in enumerate(lines):
        g = cnf.counter([X(i) for i in L], C + 1)
        cnf.add([g[0]])          # >= 1
        cnf.add([-g[C]])         # <= C
        y[li] = g[C - 1]         # y_L <-> |L ∩ S| = C
    line_of = {}
    for li, L in enumerate(lines):
        line_of[tuple(sorted(L))] = li
    lid = lambda u: idx[norm(u, p)]  # line with dual coordinates u has the same index as point u
    P0, Q1, R = idx[(0, 0, 1)], idx[(1, 0, 0)], idx[norm((1, 0, 1), p)]
    L0, L1, M1, L2 = lid((1, 0, 0)), lid((0, 1, 0)), lid((0, 0, 1)), lid((1, p - 1, 0))
    for li in (L0, L1, L2):
        assert P0 in lines[li]
    assert Q1 in lines[L1] and R in lines[L1] and Q1 in lines[M1] and P0 not in lines[M1]
    cnf.add([X(P0)]); cnf.add([X(Q1)]); cnf.add([X(R)])
    for i in lines[L0]:
        if i != P0: cnf.add([-X(i)])
    for i in lines[M1]:
        if i != Q1: cnf.add([-X(i)])
    cnf.add([y[L1]]); cnf.add([y[L2]])
    if l1 is not None:
        assert 2 <= l1 < p
        for i in lines[L1]:
            if pts[i][0] == 1 and pts[i][2] not in (0, 1):  # (1,0,t), t != 0, 1
                cnf.add([X(i) if pts[i][2] == l1 else -X(i)])
    if l2 is not None:
        assert len(set(l2)) == 3 and all(1 <= z < p for z in l2)
        for i in lines[L2]:
            if pts[i][0] == 1 and pts[i][2] != 0:  # (1,1,z), z != 0
                cnf.add([X(i) if pts[i][2] in l2 else -X(i)])
    if p0 is not None:
        assert len(p0) == k - 2 and all(2 <= m < p for m in p0)
        for m in range(2, p):
            cnf.add([y[lid((m, p - 1, 0))] if m in p0 else -y[lid((m, p - 1, 0))]])  # line mu x - y = 0
    through = {P: [li for li, L in enumerate(lines) if P in L] for P in range(N)}
    # exactly k 4-secants through P0
    g = cnf.counter([y[li] for li in through[P0]], k + 1)
    cnf.add([g[k - 1]]); cnf.add([-g[k]])
    # every point of S: s-27-ish lower bound and <= k
    lo_pt = max(0, s - 1 - 2 * p)  # j >= s-1-2p  (p=13: s-27)
    for P in range(N):
        if P == P0 or 'pt' in drop:
            continue
        g = cnf.counter([y[li] for li in through[P]], k + 1)
        cnf.add([-X(P), -g[k]])
        if lo_pt >= 1:
            cnf.add([-X(P), g[lo_pt - 1]])
    # |S| = s
    if 'size' not in drop:
        g = cnf.counter([X(i) for i in range(N)], s + 1)
        cnf.add([g[s - 1]]); cnf.add([-g[s]])
    # t4 window
    if 't4' not in drop:
        g = cnf.counter([y[li] for li in range(N)], t4max + 1)
        cnf.add([g[t4min - 1]]); cnf.add([-g[t4max]])
    return pts, lines, cnf

def main():
    a = sys.argv[1:]
    p = int(a[0])
    cs = cases(p)
    if a[1] == "--list":
        for k, s, lo, hi in cs:
            note = "  NOT COVERED by this normalisation (needs k>=2); handle separately" if k < 2 else ""
            print(f"k={k} s={s} t4 in [{lo},{hi}]{note}")
        print(f"{len(cs)} cases")
        return
    k, s = int(a[1]), int(a[2])
    if k < 2:
        sys.exit("k=1: step (C)5 needs two 4-secants through P0; this case must be encoded separately")
    match = [c for c in cs if c[0] == k and c[1] == s]
    if not match:
        sys.exit(f"(k={k}, s={s}) is excluded by counting; nothing to solve")
    _, _, lo, hi = match[0]
    drop = a[a.index('--drop') + 1].split(',') if '--drop' in a else ()
    l1 = int(a[a.index('--l1') + 1]) if '--l1' in a else None
    l2 = set(map(int, a[a.index('--l2') + 1].split(','))) if '--l2' in a else None
    p0 = set(map(int, a[a.index('--p0') + 1].split(','))) if '--p0' in a else None
    pts, lines, cnf = build(p, k, s, lo, hi, drop=drop, l1=l1, l2=l2, p0=p0)
    w = sys.stdout.write
    w(f"c PG(2,{p}) cap 4, k={k} s={s} t4 in [{lo},{hi}]{f" L1 4th point (1,0,{l1})" if l1 else ""}{f" L2 z={sorted(l2)}" if l2 else ""}{f" P0 4-secants y=mu x, mu={sorted(p0)}" if p0 else ""} (gen_cube.py)\n")
    w(f"p cnf {cnf.n} {len(cnf.cl)}\n")
    for c in cnf.cl:
        w(" ".join(map(str, c)) + " 0\n")

if __name__ == "__main__":
    main()
