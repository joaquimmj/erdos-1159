#!/usr/bin/env python3
"""Extended cube generator (part C). Reuses src/gen_cube.py (read-only import) and adds, each optional:
  --out      for every point P: not x_P  =>  #4-secants through P <= (s-(p+1))//3        (NOTES.md R1)
  --dc       for every point P: sum_{L∋P} (|L∩S|-1) = s-1 if x_P else s-(p+1)            (NOTES.md R2)
  --fmin v   x_P => #4-secants through P >= v (v from profrange.py)                       (NOTES.md R7)
  --min      every point of S lies on a tangent (minimality, ENCODING.md §3)            (NOTES.md R6)
  --elz      M1 = tangent at Q1 making Z lexmin among its translates (needs --l2)          (NOTES.md R8)
  --size2    replace the |S| = s counter by the equivalent count on the non-4-secant lines through P0 (R9)
  --lx m:Z   split: points of S on the 4-secant y = m x (m in M) are (1, m, z), z in Z (3-subset of 1..p-1)
  --cls      L1 has the least cross-ratio class among the 4-secants through P0            (NOTES.md R3)
             (order G < H < E; adds clauses forbidding smaller classes on the lines y = mu x, mu in M∪{1})
Split helpers (NOTES.md R3/R4): reps_t(p), canon_M(p,k) give the reduced lists of --l1 t and --p0 M.
usage: gen2.py p k s [--drop pt,t4] [--l1 t] [--p0 m,..] [--l2 a,b,c] [--out] [--dc] [--cls]
       gen2.py p --subsets k [--X] (print the reduced (t, M) list; --X: R5 instead of R3+R4 scaling)
"""
import itertools, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_cube import plane, norm, cases, CNF

def anh(t, p):  # the 6 cross-ratio images of t (points inf,0,1,t on a line, inf fixed)
    i = lambda u: pow(u, -1, p)
    return {t % p, i(t), (1 - t) % p, i((1 - t) % p), t * i((t - 1) % p) % p, (t - 1) * i(t) % p}

def t_classes(p):
    """orbits of {2..p-1} under the anharmonic group, ordered G (size 6) < H (contains -1) < E (size 2)"""
    seen, orbs = set(), []
    for t in range(2, p):
        if t not in seen:
            o = anh(t, p); seen |= o; orbs.append(frozenset(o))
    rank = lambda o: 2 if len(o) == 2 and (p - 1) not in o else (1 if (p - 1) in o else 0)
    return sorted(orbs, key=lambda o: (rank(o), min(o)))

def cls_rank(t, p):
    for r, o in enumerate(t_classes(p)):
        if t in o: return r

def reps_t(p):
    return [min(o) for o in t_classes(p)]

def canon_A(A, p):
    return min(tuple(sorted(a * pow(m, -1, p) % p for a in A)) for m in A)

def canon_M(p, k):
    """M (k-2 subset of 2..p-1) such that A = M ∪ {1} is the lexmin of {A/mu : mu in A}"""
    return [M for M in itertools.combinations(range(2, p), k - 2) if canon_A((1,) + M, p) == (1,) + M]

def canon_K(K, p):  # lexmin image of K under x -> (x-a)/(b-a), a != b in K (re-choice of L1 = a, L2 = b)
    return min(tuple(sorted((x - a) * pow(b - a, -1, p) % p for x in K)) for a in K for b in K if a != b)

def canon_X(p, k):
    """M such that K = {0,1} ∪ M is the lexmin of its images under re-choice of (L1, L2) (NOTES.md R5)"""
    return [M for M in itertools.combinations(range(2, p), k - 2) if canon_K((0, 1) + M, p) == (0, 1) + M]

def build2(p, k, s, t4min, t4max, C=4, drop=(), l1=None, l2=None, p0=None, out=False, dc=False, cls=False, mini=False, fmin=0, elz=False, size2=False, lx=None, l2min=None):
    pts, idx, lines = plane(p)
    N = len(pts)
    cnf = CNF(N)
    X = lambda i: i + 1
    y, G = {}, {}
    for li, L in enumerate(lines):
        g = cnf.counter([X(i) for i in L], C + 1)
        cnf.add([g[0]]); cnf.add([-g[C]])
        y[li] = g[C - 1]; G[li] = g
    lid = lambda u: idx[norm(u, p)]
    P0, Q1, R = idx[(0, 0, 1)], idx[(1, 0, 0)], idx[norm((1, 0, 1), p)]
    L0, L1, M1, L2 = lid((1, 0, 0)), lid((0, 1, 0)), lid((0, 0, 1)), lid((1, p - 1, 0))
    cnf.add([X(P0)]); cnf.add([X(Q1)]); cnf.add([X(R)])
    for i in lines[L0]:
        if i != P0: cnf.add([-X(i)])
    for i in lines[M1]:
        if i != Q1: cnf.add([-X(i)])
    cnf.add([y[L1]]); cnf.add([y[L2]])
    if l1 is not None:
        for i in lines[L1]:
            if pts[i][0] == 1 and pts[i][2] not in (0, 1):
                cnf.add([X(i) if pts[i][2] == l1 else -X(i)])
    if l2 is not None:
        for i in lines[L2]:
            if pts[i][0] == 1 and pts[i][2] != 0:
                cnf.add([X(i) if pts[i][2] in l2 else -X(i)])
    if p0 is not None:
        assert len(p0) == k - 2
        for m in range(2, p):
            cnf.add([y[lid((m, p - 1, 0))] if m in p0 else -y[lid((m, p - 1, 0))]])
    through = {P: [li for li, L in enumerate(lines) if P in L] for P in range(N)}
    g = cnf.counter([y[li] for li in through[P0]], k + 1)
    cnf.add([g[k - 1]]); cnf.add([-g[k]])
    for P in range(N):
        if P == P0 or 'pt' in drop: continue
        g = cnf.counter([y[li] for li in through[P]], k + 1)
        cnf.add([-X(P), -g[k]])
        lo_pt = max(0, s - 1 - 2 * p)
        if lo_pt >= 1: cnf.add([-X(P), g[lo_pt - 1]])
    if out:  # R1
        b = (s - (p + 1)) // 3
        if b < k:
            for P in range(N):
                if P == P0: continue
                g = cnf.counter([y[li] for li in through[P]], b + 1)
                cnf.add([X(P), -g[b]])
    if dc:  # R2: lits g2,g3,g4 of each line through P; exact sum
        for P in range(N):
            lits = [G[li][j] for li in through[P] for j in (1, 2, 3)]
            hi = s - 1
            g = cnf.counter(lits, hi + 1)
            lo_out = s - (p + 1)
            cnf.add([-g[hi]])                       # <= s-1 always
            cnf.add([-X(P), g[hi - 1]])             # in S: >= s-1
            cnf.add([X(P), -g[lo_out]])             # out: <= s-p-1
            if lo_out >= 1: cnf.add([X(P), g[lo_out - 1]])  # out: >= s-p-1
    if fmin:  # R7: x_P => #4-secants through P >= fmin (from the stdeq.py/profrange.py integer analysis)
        for P in range(N):
            if P == P0: continue
            g = cnf.counter([y[li] for li in through[P]], fmin)
            cnf.add([-X(P), g[fmin - 1]])
    if mini:  # R6: S minimal (ENCODING.md §3): every point of S lies on a tangent
        for P in range(N):
            cnf.add([-X(P)] + [-G[li][1] for li in through[P]])
    if cls:  # R3
        assert l1 is not None and p0 is not None
        r1 = cls_rank(l1, p)
        bad = lambda a, b, c: cls_rank((c - a) * pow(b - a, -1, p) % p, p) < r1
        for mu in [1] + sorted(p0):
            ids = {pts[i][2]: i for i in lines[lid((mu, p - 1, 0))] if pts[i][0] == 1}
            assert sorted(ids) == list(range(p))
            for a, b, c in itertools.combinations(range(p), 3):
                if bad(a, b, c): cnf.add([-X(ids[a]), -X(ids[b]), -X(ids[c])])
    if elz:  # R8: M1 = the tangent at Q1 giving the lexmin Z (elations (x,y,z) -> (x,y,z-cy))
        assert l2 is not None
        Z = tuple(sorted(l2))
        for c in range(1, p):
            if c not in l2 and tuple(sorted((z - c) % p for z in l2)) < Z:
                cnf.add([X(idx[norm((x, 1, c), p)]) for x in range(p)])  # line z = c y is not a tangent at Q1
    if l2min:  # split by the least z with (1,1,z) in S (exhaustive: S ∩ L2 \ {P0} is a nonempty set of (1,1,z), z in 1..p-1)
        for z in range(1, l2min + 1):
            cnf.add([X(idx[(1, 1, z)]) if z == l2min else -X(idx[(1, 1, z)])])
    if lx:  # split: the 4-secant y = m x (m in M) meets S \ {P0} exactly in (1, m, z), z in Zm ((1,m,0) is on M1)
        m, Zm = lx
        assert m in p0 and len(Zm) == 3 and 0 not in Zm
        for z in range(p):
            cnf.add([X(idx[(1, m, z)]) if z in Zm else -X(idx[(1, m, z)])])
    if size2:  # R9: |S| = s  <=>  exactly s-1-3k points on the lines y = mu x through P0 with mu not in K
        assert p0 is not None
        K = {0, 1} | set(p0)
        ex = [X(idx[(1, mu, z)]) for mu in range(p) if mu not in K for z in range(p)]
        e = s - 1 - 3 * k
        g = cnf.counter(ex, e + 1)
        if e >= 1: cnf.add([g[e - 1]])
        cnf.add([-g[e]])
    if 'size' not in drop and not size2:
        g = cnf.counter([X(i) for i in range(N)], s + 1)
        cnf.add([g[s - 1]]); cnf.add([-g[s]])
    if 't4' not in drop:
        g = cnf.counter([y[li] for li in range(N)], t4max + 1)
        cnf.add([g[t4min - 1]]); cnf.add([-g[t4max]])
    return pts, lines, cnf

def main():
    a = sys.argv[1:]
    p = int(a[0])
    if a[1] == "--subsets":
        k = int(a[2])
        for t in reps_t(p):
            for M in (canon_X(p, k) if '--X' in a else canon_M(p, k)): print(t, ".".join(map(str, M)))
        return
    k, s = int(a[1]), int(a[2])
    lo, hi = [c[2:] for c in cases(p) if c[:2] == (k, s)][0]
    opt = lambda f: a[a.index(f) + 1] if f in a else None
    drop = opt('--drop').split(',') if opt('--drop') else ()
    l1 = int(opt('--l1')) if opt('--l1') else None
    l2 = set(map(int, opt('--l2').split(','))) if opt('--l2') else None
    p0 = set(map(int, opt('--p0').split(','))) if opt('--p0') else None
    _, _, cnf = build2(p, k, s, lo, hi, drop=drop, l1=l1, l2=l2, p0=p0,
                       out='--out' in a, dc='--dc' in a, cls='--cls' in a, mini='--min' in a, fmin=int(opt('--fmin') or 0), elz='--elz' in a, size2='--size2' in a, l2min=int(opt('--l2min') or 0) or None,
                       lx=(lambda v: v and (int(v.split(':')[0]), set(map(int, v.split(':')[1].split(',')))))(opt('--lx')))
    w = sys.stdout.write
    w(f"c gen2.py {' '.join(a)}\np cnf {cnf.n} {len(cnf.cl)}\n")
    for c in cnf.cl: w(" ".join(map(str, c)) + " 0\n")

if __name__ == "__main__":
    main()
