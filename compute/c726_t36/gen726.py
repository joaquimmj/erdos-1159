#!/usr/bin/env python3
"""Case CNF of gen_cube.py (drop pt,t4 semantics, same point variables 1..N) plus the level-2 structure of a (k, s, t4)
sub-case.  Written for q=13 case 7-24 with t4 = 40 (../c724_t40/NOTE724.md); this copy (compute/c724_t39, NOTE.md) adds
--nov4, --outv4 b >= 2, --sec2tri, --stypes.  With none of these four options the CNF is identical to ../c724_t40/gen724.py.
Parametric so that it can be tested on real sets (test724.py).
usage: gen724.py p k s --t4 T [--t3 n] [--v4min a] [--outv4 b] [--def D] [--tan m] [--p0type v1,v2,v3]
                       [--n5max c] [--l1 t] [--p0 m1,..]  > f.cnf
 --t4 T     : exactly T 4-secants.          --t3 n : exactly n 3-secants.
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
 --p0type v1,v2,v3 : P0 lies on exactly v1 tangents, v2 2-secants, v3 3-secants (and k 4-secants)."""
import sys, os
REPO = os.environ.get('REPO') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); sys.path.insert(0, os.path.join(REPO, 'src'))
from gen_cube import plane, norm, CNF

def build(p, k, s, t4, t3=None, v4min=0, outv4=0, D=None, tan=0, p0type=None, n5max=None, l1=None, p0=None, pencil=None, pcount=False, defect=None, out3=None, l2=None, l2min=None,
          nov4=(), sec2tri=None, stypes=None, frame2=False, sec2pair=None, l1one=False, l1set=None, l2set=None, notypes=None, uniq2=True, l12any=False, p0min=None,
          cnt=None, sec4cube=None, frame3=False, rows=None, cols=None, frame4=None, t2=None):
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
    cross = lambda u, w: ((u[1]*w[2] - u[2]*w[1]) % p, (u[2]*w[0] - u[0]*w[2]) % p, (u[0]*w[1] - u[1]*w[0]) % p)   # line through u, w
    P0, Q1, R = idx[(0, 0, 1)], idx[(1, 0, 0)], idx[norm((1, 0, 1), p)]
    L0, L1, M1, L2 = lid((1, 0, 0)), lid((0, 1, 0)), lid((0, 0, 1)), lid((1, p - 1, 0))
    if frame4 is not None:   # NOTE.md §2 (frame D): D = (0,0,1) not in S; its 4-secants are x = 0, y = 0, y = x, y = lam x,
        lam, Zinf, Z0, Z1 = frame4   # every other line through D is a tangent; S cap {x=0} = (0,1,Zinf), S cap {y=0} = (1,0,Z0), S cap {y=x} = (1,1,Z1)
        assert not frame2 and not frame3 and l1 is None and l2 is None and l2min is None and pencil is None and p0 is None and p0type is None and not p0min
        assert lam not in (0, 1) and 0 <= lam < p and all(len(set(Z)) == 4 and all(0 <= z < p for z in Z) for Z in (Zinf, Z0, Z1) if Z is not None)
        cnf.add([-X(P0)])
        four = {lid((1, 0, 0)), lid((0, 1, 0)), lid((1, p - 1, 0)), lid((lam, p - 1, 0))}
        for li, L in enumerate(lines):
            if P0 not in L: continue
            if li in four: cnf.add([y[li]])
            else: cnf.add([-G[li][1]])                          # |L cap S| = 1
        for coef, Z in (((1, 0, 0), Zinf), ((0, 1, 0), Z0), ((1, p - 1, 0), Z1)):
            if Z is None: continue
            for i in lines[lid(coef)]:
                if i != P0: cnf.add([X(i) if pts[i][2] in Z else -X(i)])
    elif frame3: pass                                         # NOTE.md §2: no P0 in frame 3
    elif not frame2: cnf.add([X(P0)]); cnf.add([X(Q1)]); cnf.add([X(R)])
    else: cnf.add([X(P0)])
    if not frame3 and frame4 is None:
        for i in lines[L0]:
            if i != P0: cnf.add([-X(i)])
    if frame4 is not None: pass
    elif frame3:   # compute/c726_t36/NOTE.md §2: {z = 0} is the unique 2-secant, S cap {z = 0} = {A, B} = {(1,0,0), (0,1,0)};
        assert not frame2 and l1 is None and l2 is None and l2min is None and pencil is None and p0 is None and p0type is None and not p0min
        cnf.add([G[M1][1]]); cnf.add([-G[M1][2]])
        for li in range(len(lines)):
            if li != M1 and uniq2: cnf.add([-G[li][1], G[li][2]])   # every other line: |l cap S| != 2
        PA, PB = idx[(1, 0, 0)], idx[(0, 1, 0)]
        for i in lines[M1]: cnf.add([X(i) if i in (PA, PB) else -X(i)])
        for coef, pat in ((lambda c: (0, 1, (-c) % p), rows), (lambda c: (1, 0, (-c) % p), cols)):   # rows y = c (through A), cols x = c (through B)
            if pat is None: continue
            assert sorted(pat) == list(range(p)) and all(v in (1, 3, 4) for v in pat.values()), pat
            for c, sz in pat.items():
                g = G[lid(coef(c))]
                if sz >= 2: cnf.add([g[sz - 1]])
                if sz <= 3: cnf.add([-g[sz]])
    elif not frame2:
        for i in lines[M1]:
            if i != Q1: cnf.add([-X(i)])
    else:   # compute/c726_t36/NOTE.md §2: M1 = {z = 0} is the unique 2-secant (no Q1, R units)
        assert l1 is None and l2 is None and l2min is None
        cnf.add([G[M1][1]]); cnf.add([-G[M1][2]])
        for li in range(len(lines)):
            if li != M1 and uniq2: cnf.add([-G[li][1], G[li][2]])   # every other line: |l cap S| != 2 (uniq2=False: tests only)
        if sec2pair is not None:   # S cap {z = 0} = {(1,a,0), (1,b,0)}
            assert len(set(sec2pair)) == 2 and all(0 <= m < p for m in sec2pair)
            for i in lines[M1]: cnf.add([X(i) if (pts[i][0] == 1 and pts[i][1] in sec2pair) else -X(i)])
        if l1one: cnf.add([X(R)])                             # (1,0,1) in S
        for Ls, zs in ((L1, l1set), (L2, l2set)):            # S cap L = {P0} + {(1, m, z): z in zs}
            if zs is None: continue
            assert len(set(zs)) == len(zs) in (2, 3) and all(0 <= z < p for z in zs)
            for i in lines[Ls]:
                if i != P0: cnf.add([X(i) if pts[i][2] in zs else -X(i)])
    if frame3 or frame4 is not None: pass
    elif not l12any: cnf.add([y[L1]]); cnf.add([y[L2]])
    else: assert frame2 and pencil is not None and p0 is None   # sizes of L1, L2 come from --pencil (with --pen01)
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
    through = {P: [li for li, L in enumerate(lines) if P in L] for P in range(N)}
    h3 = {}
    def three(li):  # [|l cap S| = 3], created once per line
        if li not in h3: h3[li] = andnot(G[li][2], G[li][3])
        return h3[li]
    if stypes is not None:
        stypes = [tuple(v) for v in stypes]
        assert all(len(v) == 4 and sum(v) == p + 1 and v[1] + 2*v[2] + 3*v[3] == s - 1 and v[3] <= k for v in stypes), stypes
        allowed = {(v[2], v[3]) for v in stypes}; C3 = max(c for c, _ in allowed) + 1
    if notypes is not None:
        notypes = [tuple(v) for v in notypes]
        assert all(len(v) == 4 and sum(v) == p + 1 and v[0] + 2*v[1] + 3*v[2] + 4*v[3] == s for v in notypes), notypes
        oallowed = {(v[2], v[3]) for v in notypes}; CO = max(c for c, _ in oallowed) + 1
    if not frame3 and frame4 is None: exactly([y[li] for li in through[P0]], k)
    if p0type is not None:
        v1, v2, v3 = p0type; assert v1 + v2 + v3 + k == p + 1
        exactly([andnot(G[li][1], G[li][2]) for li in through[P0]], v2)
        exactly([andnot(G[li][2], G[li][3]) for li in through[P0]], v3)
    def ge(c, j): return True if j <= 0 else (False if j > len(c) else c[j - 1])
    def clause(*ls):  # ls: int literals or True/False constants
        if True not in ls: cnf.add([l for l in ls if l is not False])
    neg = lambda l: (not l) if isinstance(l, bool) else -l
    dl = []; n5 = []; dfl = []; o3 = []; o4 = []
    if cnt is not None:   # compute/c726_t36: cnt = {(side, j): (lo, hi)}, side 'S' or 'O', 0 <= j <= k
        assert all(sd in 'SO' and 0 <= j <= k and 0 <= lo <= hi for (sd, j), (lo, hi) in cnt.items())
        cntl = {key: [] for key in cnt}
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
        if cnt is not None:                                       # [P in S (side 'S') / not in S ('O'), v4 = j]
            for key in cntl:
                sd, j = key; e = cnf.new(); xl = X(P) if sd == 'S' else -X(P)
                cnf.add([-e, xl]); cnf.add([-e, -gp[j]])
                if j >= 1: cnf.add([-e, gp[j - 1]])
                cnf.add([e, -xl] + ([-gp[j - 1]] if j >= 1 else []) + [gp[j]]); cntl[key].append(e)
        if sec4cube is not None: o4.append(andnot(gp[3], X(P)))  # [P not in S, v4 >= 4]  (o4[P])
        for j in nov4:                                            # P in S -> v4 != j
            assert 1 <= j <= k; cnf.add([-X(P), -gp[j - 1], gp[j]])
        if stypes is not None:                                    # P in S -> (v3, v4) allowed
            hc = cnf.counter([three(li) for li in through[P]], C3)
            cnf.add([-X(P), -hc[C3 - 1]])                         # v3 <= C3 - 1
            for d in range(k + 1):
                for c in range(C3):
                    if (c, d) in allowed: continue
                    clause(-X(P), neg(ge(gp, d)), ge(gp, d + 1), neg(ge(hc, c)), ge(hc, c + 1))
        if notypes is not None:                                   # P not in S -> (v3, v4) in the allowed outside set
            hco = cnf.counter([three(li) for li in through[P]], CO)
            cnf.add([X(P), -hco[CO - 1]])
            for d in range(len(gp) + 1):
                for c in range(CO):
                    if (c, d) in oallowed: continue
                    clause(X(P), neg(ge(gp, d)), ge(gp, d + 1), neg(ge(hco, c)), ge(hco, c + 1))
        if p0min and P != P0 and pts[P][2] != 0:                 # NOTE.md §2 (choice of P0): P in S off l with v4 = k ->
            assert frame2 and sec2pair is not None and p0min in (1, 2)  # at least p0min 4-secants among PA, PB ({A, B} = S cap l)
            ya, yb = (y[lid(cross(pts[P], (1, m, 0)))] for m in sec2pair)
            if p0min == 1: cnf.add([-X(P), -gp[k - 1], ya, yb])
            else: cnf.add([-X(P), -gp[k - 1], ya]); cnf.add([-X(P), -gp[k - 1], yb])
        if P != P0 or frame3 or frame4 is not None: cnf.add([-X(P), -gp[k]])                      # v4 <= k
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
    if sec4cube is not None:  # every 4-secant carries <= sec4cube points outside S with v4 >= 4 (Lemma T frame at s = 26)
        for li, L in enumerate(lines):
            g = cnf.counter([o4[P] for P in L], sec4cube + 1); cnf.add([-y[li], -g[sec4cube]])
    if cnt is not None:
        for key, (lo, hi) in cnt.items():
            g = cnf.counter(cntl[key], min(hi + 1, len(cntl[key])))
            if hi < len(cntl[key]): cnf.add([-g[hi]])
            if lo > 0: cnf.add([g[lo - 1]])
    if t2 is not None: exactly([andnot(G[li][1], G[li][2]) for li in range(len(lines))], t2)   # exactly t2 2-secants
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
    exactly([y[li] for li in range(N)], t4)
    if t3 is not None: exactly([three(li) for li in range(N)], t3)
    build.last_G = G   # for test726.py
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
              stypes=[tuple(map(int, t.split(','))) for t in opt('--stypes', str).split(';')] if '--stypes' in a else None, out3=tuple(map(int, opt('--out3', str).split('-'))) if '--out3' in a else None)
    zl = lambda n: tuple(map(int, opt(n, str).split(','))) if n in a else None
    kw.update(frame2='--frame2' in a, sec2pair=zl('--sec2pair'), l1one='--l1one' in a, l1set=zl('--l1set'), l2set=zl('--l2set'),
              notypes=[tuple(map(int, t.split(','))) for t in opt('--notypes', str).split(';')] if '--notypes' in a else None)
    kw['l12any'] = '--l12any' in a; kw['p0min'] = opt('--p0min')
    if '--cnt' in a:   # e.g. "S7:6-12;O4:21-27"
        kw['cnt'] = {(t[0], int(t[1:t.index(':')])): tuple(map(int, t[t.index(':') + 1:].split('-'))) for t in opt('--cnt', str).split(';')}
    if '--sec4cube' in a: kw['sec4cube'] = opt('--sec4cube')
    if '--frame4' in a:   # "lam;Zinf;Z0;Z1" (Z1 may be omitted)
        f4 = opt('--frame4', str).split(';'); kw['frame4'] = (int(f4[0]),) + tuple({int(z) for z in f4[i].split(',')} if len(f4) > i else None for i in (1, 2, 3))
    if '--t2' in a: kw['t2'] = opt('--t2')
    if '--frame3' in a:   # --rows / --cols: projective sizes of the lines y = c / x = c, c = 0..p-1 (comma list)
        kw['frame3'] = True
        for n in ('rows', 'cols'):
            if '--' + n in a: kw[n] = dict(enumerate(zl('--' + n)))
    if '--pencil' in a:
        pen = dict(zip((0, 1), zl('--pen01') or (4, 4)))
        for sz, part in zip((4, 1, 2, 3), opt('--pencil', str).split(';')):
            for m in part.split(','):
                if m and m != '-': pen[int(m)] = sz
        assert sorted(pen) == list(range(p)), pen; kw['pencil'] = pen
    _, _, cnf = build(p, k, s, opt('--t4'), **kw)
    w = sys.stdout.write
    w(f"c gen724 p={p} k={k} s={s} t4={opt('--t4')} {kw}\n")
    w(f"p cnf {cnf.n} {len(cnf.cl)}\n")
    for c in cnf.cl: w(" ".join(map(str, c)) + " 0\n")
