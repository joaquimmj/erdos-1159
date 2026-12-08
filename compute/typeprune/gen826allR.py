#!/usr/bin/env python3
"""compute/typeprune copy of compute/allt4/gen826all.py; only change: option --t4set "a-b,c,..." (number of 4-secants
in the given set; without it the output is byte-identical, test_t4set.py).
Case CNF of gen_cube.py (drop pt,t4 semantics, same point variables 1..N) plus the level-2 structure of a (k, s, t4)
sub-case.  Written for q=13 case 7-24 with t4 = 40 (../c724_t40/NOTE724.md); ../c724_t39/gen724.py added --nov4,
--outv4 b >= 2, --sec2tri, --stypes.  This copy (compute/c826_t48, NOTE.md) adds --two, --sec4cube, --outcnt; with none of
these three options the CNF is identical to ../c724_t39/gen724.py (test826.py).
Parametric so that it can be tested on real sets (test826.py).
usage: gen826all.py p k s [--t4 T] [--t3 n] [--v4min a] [--outv4 b] [--def D] [--tan m] [--p0type v1,v2,v3]
                       [--n5max c] [--l1 t] [--p0 m1,..]  > f.cnf
 --t4 T     : exactly T 4-secants (compute/c826_all: optional; omitted = no constraint on the number of 4-secants).          --t3 n : exactly n 3-secants.
 --v4min a  : every point of S lies on >= a 4-secants.   --outv4 b : every point outside S lies on >= b 4-secants
              (b = 1: the clause of c724_t40 'on some 4-secant'; b >= 2: via the point's 4-secant counter).
 --nov4 j1,j2 : no point of S lies on exactly j 4-secants (j in the list).
 --sec2tri lo-hi : every 2-secant carries between lo and hi points outside S with v4 >= 3.
 --stypes "v1,v2,v3,v4;..." : every point of S has one of the listed types (v1..v4 = number of 1-,2-,3-,4-secants on it);
              encoded through (v3, v4), which determine the type since v1+v2+v3+v4 = p+1 and v2+2v3+3v4 = s-1.
 --def D    : sum_{P in S} (k - v4(P)) = D exactly (needs --v4min; = k s - 4 T by double counting).
 --n5max c  : at most c points of S have v4 = v4min.
 --tan m    : every point of S lies on >= m tangents (Blokhuis-Brouwer 1986: m = 2p+1-s).
 --pencil "M;T;B2;B3" : sizes of all lines y = mu x through P0 (4, 1, 2, 3 for mu in M, T, B2, B3; mu = 0, 1 are 4).
 --pcount   : for every point P, sum_{l on P} (|l cap S| - 1) = s - 1 if P in S, s - p - 1 if not (double counting; always sound).
 --defect n : #(P in S with v4 = v4min) + #(P not in S with v4 = 1) = n.   --out3 lo-hi : lo <= #(P not in S with v4 >= 3) <= hi.
 --l2 a,b,c : S on L2 is P0 and (1,1,z), z in {a,b,c} (ENCODING.md §9).
 --p0type v1,v2,v3 : P0 lies on exactly v1 tangents, v2 2-secants, v3 3-secants (and k 4-secants).
 new in compute/c826_t48:
 --two z    : (needs --pencil with exactly one slope b of size 2) S on the 2-secant y = b x is P0 and (1,b,z), z in 1..p-1
              (NOTE.md §2: (1,b,0) lies on M1 = {z = 0}, a tangent at Q1).
 --sec4cube m[:j] : every 4-secant carries at most m points outside S with v4 >= j (default j = 4: Lemma T form at s = 26,
              NOTE.md §1; other j only for tests).
 --outcnt "j:lo-hi;..." : lo <= #(P not in S with v4 = j exactly) <= hi, for each listed j (0 <= j <= k-1)."""
import sys, os
REPO = os.environ.get('REPO') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); sys.path.insert(0, os.path.join(REPO, 'src'))
from gen_cube import plane, norm, CNF

def build(p, k, s, t4, t3=None, v4min=0, outv4=0, D=None, tan=0, p0type=None, n5max=None, l1=None, p0=None, pencil=None, pcount=False, defect=None, out3=None, l2=None, l2min=None,
          nov4=(), sec2tri=None, stypes=None, two=None, sec4cube=None, outcnt=None, sec4thr=4, t4set=None):
    pts, idx, lines = plane(p); N = len(pts); cnf = CNF(N); X = lambda i: i + 1
    G = {}
    for li, L in enumerate(lines):
        g = cnf.counter([X(i) for i in L], 5); cnf.add([g[0]]); cnf.add([-g[4]]); G[li] = g
    y = {li: G[li][3] for li in G}
    def andnot(a, b):  # fresh d <-> a and not b
        d = cnf.new(); cnf.add([-d, a]); cnf.add([-d, -b]); cnf.add([d, -a, b]); return d
    def exactly(lits, n):
        if not lits:
            if n: cnf.add([])   # sum of nothing = n > 0: unsatisfiable
            return
        g = cnf.counter(lits, n + 1)
        if n >= 1: cnf.add([g[n - 1]])
        cnf.add([-g[n]])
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
            if pts[i][0] == 1 and pts[i][2] not in (0, 1): cnf.add([X(i) if pts[i][2] == l1 else -X(i)])
    if l2 is not None:  # S on L2 = {P0} + {(1,1,z): z in l2} (ENCODING.md §9)
        assert len(set(l2)) == 3 and all(1 <= z < p for z in l2)
        for i in lines[L2]:
            if pts[i][0] == 1 and pts[i][2] != 0: cnf.add([X(i) if pts[i][2] in l2 else -X(i)])
    if l2min is not None:  # min{z : (1,1,z) in S} = l2min (a partition of §9 by the smallest z)
        for i in lines[L2]:
            if pts[i][0] == 1 and 0 < pts[i][2] <= l2min: cnf.add([X(i) if pts[i][2] == l2min else -X(i)])
    if p0 is not None:
        assert len(p0) == k - 2
        for m in range(2, p): cnf.add([y[lid((m, p - 1, 0))] if m in p0 else -y[lid((m, p - 1, 0))]])
    if pencil is not None:  # {mu: |line y = mu x  ∩ S|} for every mu in 0..p-1 (canonical P0 pencil, NOTE724.md)
        for m, sz in pencil.items():
            g = G[lid((m, p - 1, 0))]
            if sz >= 2: cnf.add([g[sz - 1]])
            if sz <= 3: cnf.add([-g[sz]])
    if two is not None:  # new (c826_t48): S on the unique 2-secant y = b x through P0 is P0 and (1,b,two)
        assert pencil is not None and 1 <= two < p
        bs = [m for m, sz in pencil.items() if sz == 2]; assert len(bs) == 1, pencil
        for i in lines[lid((bs[0], p - 1, 0))]:
            if pts[i][0] == 1 and pts[i][2] != 0: cnf.add([X(i) if pts[i][2] == two else -X(i)])
    through = {P: [li for li, L in enumerate(lines) if P in L] for P in range(N)}
    h3 = {}
    def three(li):  # [|l cap S| = 3], created once per line
        if li not in h3: h3[li] = andnot(G[li][2], G[li][3])
        return h3[li]
    if stypes is not None:
        stypes = [tuple(v) for v in stypes]
        assert all(len(v) == 4 and sum(v) == p + 1 and v[1] + 2*v[2] + 3*v[3] == s - 1 and v[3] <= k for v in stypes), stypes
        allowed = {(v[2], v[3]) for v in stypes}; C3 = max(c for c, _ in allowed) + 1
    exactly([y[li] for li in through[P0]], k)
    if p0type is not None:
        v1, v2, v3 = p0type; assert v1 + v2 + v3 + k == p + 1
        exactly([andnot(G[li][1], G[li][2]) for li in through[P0]], v2)
        exactly([andnot(G[li][2], G[li][3]) for li in through[P0]], v3)
    def ge(c, j): return True if j <= 0 else (False if j > len(c) else c[j - 1])
    def clause(*ls):  # ls: int literals or True/False constants
        if True not in ls: cnf.add([l for l in ls if l is not False])
    neg = lambda l: (not l) if isinstance(l, bool) else -l
    dl = []; n5 = []; dfl = []; o3 = []; o4 = []; oc = {j: [] for j in (outcnt or {})}
    for P in range(N):
        gp = cnf.counter([y[li] for li in through[P]], k + 1)
        if pcount:  # (v2+v3+v4) + (v3+v4) + v4 = sum_{l on P} (|l cap S| - 1) = s-1 (P in S), s-p-1 (P not in S)
            A = cnf.counter([G[li][1] for li in through[P]], p + 1); B = cnf.counter([G[li][2] for li in through[P]], p + 1)
            for cond, T in ((-X(P), s - 1), (X(P), s - p - 1)):   # cond = literal that is false when the case applies
                for a in range(len(gp) + 1):
                    for b in range(len(B) + 1):
                        clause(cond, neg(ge(gp, a)), neg(ge(B, b)), neg(ge(A, T - a - b + 1)))          # sum <= T
                        if a < len(gp) and b < len(B): clause(cond, ge(gp, a + 1), ge(B, b + 1), ge(A, T - a - b))  # sum >= T
        if defect is not None:
            e = cnf.new(); cnf.add([-e, -X(P)]); cnf.add([-e, gp[0]]); cnf.add([-e, -gp[1]]); cnf.add([e, X(P), -gp[0], gp[1]])
            dfl.append(e); dfl.append(andnot(X(P), gp[v4min]))    # [P not in S, v4 = 1], [P in S, v4 = v4min]
        if out3 is not None or sec2tri is not None: o3.append(andnot(gp[2], X(P)))   # [P not in S, v4 >= 3]  (o3[P])
        if sec4cube is not None: o4.append(andnot(gp[sec4thr - 1], X(P)))   # new: [P not in S, v4 >= sec4thr (4)]  (o4[P])
        if outcnt is not None:                                    # new: [P not in S, v4 = j]
            for j in outcnt:
                assert 0 <= j < len(gp)
                e = cnf.new(); lits = [-X(P), gp[j - 1] if j else True, -gp[j]]   # e <-> (not x_P) and v4 >= j and not v4 >= j+1
                for l in lits:
                    if l is not True: cnf.add([-e, l])
                cnf.add([e] + [neg(l) for l in lits if l is not True]); oc[j].append(e)
        for j in nov4:                                            # P in S -> v4 != j
            assert 1 <= j <= k; cnf.add([-X(P), -gp[j - 1], gp[j]])
        if stypes is not None:                                    # P in S -> (v3, v4) allowed
            hc = cnf.counter([three(li) for li in through[P]], C3)
            cnf.add([-X(P), -hc[C3 - 1]])                         # v3 <= C3 - 1
            for d in range(k + 1):
                for c in range(C3):
                    if (c, d) in allowed: continue
                    clause(-X(P), neg(ge(gp, d)), ge(gp, d + 1), neg(ge(hc, c)), ge(hc, c + 1))
        if P != P0: cnf.add([-X(P), -gp[k]])                      # v4 <= k
        if v4min: cnf.add([-X(P), gp[v4min - 1]])                # v4 >= v4min on S
        if outv4 == 1: cnf.add([X(P)] + [y[li] for li in through[P]])  # outside: on some 4-secant
        elif outv4 >= 2: cnf.add([X(P), gp[outv4 - 1]])                  # outside: on >= outv4 4-secants
        if D is not None:
            for j in range(v4min + 1, k + 1): dl.append(andnot(X(P), gp[j - 1]))   # [P in S, v4 < j]
        if n5max is not None: n5.append(andnot(X(P), gp[v4min]))                   # [P in S, v4 = v4min]
        if tan:
            tc = cnf.counter([-G[li][1] for li in through[P]], tan); cnf.add([-X(P), tc[tan - 1]])
    if sec2tri is not None:   # every 2-secant l: lo <= #(P on l, P not in S, v4(P) >= 3) <= hi
        lo, hi = sec2tri; assert 0 <= lo <= hi
        for li, L in enumerate(lines):
            two = andnot(G[li][1], G[li][2]); g = cnf.counter([o3[P] for P in L], min(hi + 1, len(L)))
            if lo > 0: cnf.add([-two, g[lo - 1]])
            if hi < len(L): cnf.add([-two, -g[hi]])
    if sec4cube is not None:  # new: every 4-secant l carries <= sec4cube points P not in S with v4(P) >= sec4thr (default 4)
        m = sec4cube; assert m >= 0
        for li, L in enumerate(lines):
            if m < len(L): g = cnf.counter([o4[P] for P in L], m + 1); cnf.add([-y[li], -g[m]])
    if outcnt is not None:    # new: lo <= #(P not in S, v4 = j) <= hi
        for j, (lo, hi) in outcnt.items():
            assert 0 <= lo <= hi
            g = cnf.counter(oc[j], min(hi + 1, len(oc[j])))
            if hi < len(oc[j]): cnf.add([-g[hi]])
            if lo > 0: cnf.add([g[lo - 1]])
    if D is not None: exactly(dl, D)
    if defect is not None: exactly(dfl, defect)
    if out3 is not None:
        lo, hi = out3; g = cnf.counter(o3, min(max(lo, hi + 1), len(o3)))
        if hi < 0: cnf.add([])
        elif hi < len(o3): cnf.add([-g[hi]])
        if lo > len(o3): cnf.add([])
        elif lo > 0: cnf.add([g[lo - 1]])
    if n5max is not None:
        g = cnf.counter(n5, n5max + 1); cnf.add([-g[n5max]])
    exactly([X(i) for i in range(N)], s)
    if t4 is not None: exactly([y[li] for li in range(N)], t4)   # compute/c826_all: --t4 optional (no t4 constraint)
    if t4set is not None:  # compute/typeprune: number of 4-secants in the set t4set (g[j] <-> #4-secants >= j+1)
        lo, hi = min(t4set), max(t4set); g = cnf.counter([y[li] for li in range(N)], hi + 1)
        if lo >= 1: cnf.add([g[lo - 1]])
        cnf.add([-g[hi]])
        for v in range(lo + 1, hi):
            if v not in t4set: cnf.add([-g[v - 1], g[v]])   # not exactly v
    if t3 is not None: exactly([three(li) for li in range(N)], t3)
    return pts, lines, cnf

if __name__ == '__main__':
    a = sys.argv[1:]; p, k, s = map(int, a[:3])
    opt = lambda n, f=int: f(a[a.index(n) + 1]) if n in a else None
    tri = lambda v: tuple(map(int, v.split(',')))
    kw = dict(t3=opt('--t3'), v4min=opt('--v4min') or 0, outv4=opt('--outv4') or 0, D=opt('--def'), tan=opt('--tan') or 0,
              p0type=opt('--p0type', tri), n5max=opt('--n5max'), l1=opt('--l1'), p0=set(opt('--p0', tri)) if '--p0' in a else None,
              pcount='--pcount' in a, defect=opt('--defect'), l2=set(opt('--l2', tri)) if '--l2' in a else None, l2min=opt('--l2min'),
              nov4=tuple(map(int, opt('--nov4', str).split(','))) if '--nov4' in a else (),
              sec2tri=tuple(map(int, opt('--sec2tri', str).split('-'))) if '--sec2tri' in a else None,
              stypes=[tuple(map(int, t.split(','))) for t in opt('--stypes', str).split(';')] if '--stypes' in a else None,
              two=opt('--two'), sec4cube=int(opt('--sec4cube', str).split(':')[0]) if '--sec4cube' in a else None,
              sec4thr=int((opt('--sec4cube', str) + ':4').split(':')[1]) if '--sec4cube' in a else 4,
              outcnt={int(t.split(':')[0]): tuple(map(int, t.split(':')[1].split('-'))) for t in opt('--outcnt', str).split(';')} if '--outcnt' in a else None, out3=tuple(map(int, opt('--out3', str).split('-'))) if '--out3' in a else None)
    if '--pencil' in a:
        pen = {0: 4, 1: 4}
        for sz, part in zip((4, 1, 2, 3), opt('--pencil', str).split(';')):
            for m in part.split(','):
                if m and m != '-': pen[int(m)] = sz
        assert sorted(pen) == list(range(p)), pen; kw['pencil'] = pen
    if '--t4set' in a:  # compute/typeprune: --t4set "a-b,c,..."
        ts = set()
        for part in opt('--t4set', str).split(','):
            u, v = (part.split('-') + [part])[:2]; ts |= set(range(int(u), int(v) + 1))
        kw['t4set'] = sorted(ts)
    _, _, cnf = build(p, k, s, opt('--t4'), **kw)
    w = sys.stdout.write
    w(f"c gen724 p={p} k={k} s={s} t4={opt('--t4')} {kw}\n")
    w(f"p cnf {cnf.n} {len(cnf.cl)}\n")
    for c in cnf.cl: w(" ".join(map(str, c)) + " 0\n")
