#!/usr/bin/env python3
"""Item CNF of ../c929_all (gen826all.py, byte copy) plus extra clauses APPENDED at the end (so the base item CNF is a
prefix of every CNF printed here).  Options on top of the gen826all.py command line:
  --elz        R8 (ENCODING.md §12.6, NOTE_R8_R9.md): for c in 1..p-1, c not in Z, sorted(Z - c) <lex Z:
               the line z = c y (through Q1) is not a tangent: OR_x x_(x:1:c).   (needs --l2 Z)
  --lx m:a,b,c split on a further 4-secant y = m x of P0 (m a slope of size 4 in the pencil): S on it = P0 + (1,m,z), z in Zm.
  --clsfr      class lex-leader over the pencil frames: for every frame (L0', L1', L2') != (INF, 0, 1) that maps the pencil to
               itself (same canonical labeling), the 4-secant y = L1' x must not have a smaller anharmonic class than L1
               (class order 3 < 2 < 4, gen2.t_classes): clauses NOT(a and b and c) on y = L1' x for bad triples.
  --drop g1,g2 drop clause groups of the base CNF (a relaxation: UNSAT of the rest implies UNSAT of the item):
               pt = the per-point block (4-secant counter of every point, v4 <= k off P0), size = the |S| = s counter.
  --clsvec     full class lex-leader over the pencil frames: with v(F) = (class of the 4-secant with slope mu in the
               normal form of frame F, mu = 0, 1, then M ascending), require v(id) <=lex v(F) for every frame F that
               gives the same canonical pencil (one-hot class indicators per 4-secant, chained lex encoding).
  --cls m:r    (split, experiments) the 4-secant y = m x has class r (0: G, 1: H = {2,7,12}, 2: E = {4,10}).
  --size2      R9: exactly s-1-3k points of S on the non-4-secant lines through P0 (equivalent to |S| = s given the rest).
  (--two z0 of gen826all.py: the unique further point of the 2-secant through P0 is (1,b,z0).)
usage: genh.py <gen826all args> [--elz] [--lx m:Zm] [--size2] > f.cnf"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen826all
from gen_cube import norm

def frames(pen, p):
    """frames (L0, L1, L2) of the pencil (slope mu, INF = p for x = 0) whose Moebius normalisation gives the same labeling"""
    import itertools
    INF = p; PTS = list(range(p)) + [INF]
    def act(m, x):
        a, b, c, d = m
        if x == INF: return INF if c == 0 else a * pow(c, -1, p) % p
        num, den = (a*x + b) % p, (c*x + d) % p
        return INF if den == 0 else num * pow(den, -1, p) % p
    tau = dict(pen); tau[INF] = 1; out = []
    for m in itertools.product(range(p), repeat=4):
        if (m[0]*m[3] - m[1]*m[2]) % p == 0: continue
        key = (act(m, INF), act(m, 0), act(m, 1))
        if tau[key[0]] == 1 and tau[key[1]] == 4 and tau[key[2]] == 4 and all(tau[act(m, x)] == tau[x] for x in range(p)):
            out.append(key)
    return sorted(set(out))

def anh(t, p):  # the 6 cross-ratio images of t (as in ../q13_10_31_lx/gen2.py)
    i = lambda u: pow(u, -1, p)
    return {t % p, i(t), (1 - t) % p, i((1 - t) % p), t * i((t - 1) % p) % p, (t - 1) * i(t) % p}

def t_classes(p):
    """orbits of {2..p-1} under the anharmonic group, ordered G (size 6) < H (contains -1) < E (size 2); = gen2.t_classes"""
    seen, orbs = set(), []
    for t in range(2, p):
        if t not in seen:
            o = anh(t, p); seen |= o; orbs.append(frozenset(o))
    rank = lambda o: 2 if len(o) == 2 and (p - 1) not in o else (1 if (p - 1) in o else 0)
    return sorted(orbs, key=lambda o: (rank(o), min(o)))

def class_rank(p):
    T = t_classes(p)
    return lambda t: [r for r, o in enumerate(T) if t % p in o][0]

def moebius_inv(F, p):
    """the map x -> g^-1(x) on slopes (INF = p) of the Moebius g sending the frame F = (L0, L1, L2) to (INF, 0, 1)"""
    import itertools
    INF = p
    def act(m, x):
        a, b, c, d = m
        if x == INF: return INF if c == 0 else a * pow(c, -1, p) % p
        num, den = (a*x + b) % p, (c*x + d) % p
        return INF if den == 0 else num * pow(den, -1, p) % p
    for m in itertools.product(range(p), repeat=4):
        if (m[0]*m[3] - m[1]*m[2]) % p and (act(m, INF), act(m, 0), act(m, 1)) == tuple(F):
            return {x: act(m, x) for x in list(range(p)) + [INF]}

def main(argv):
    extra = {'--elz': 0, '--size2': 0, '--lx': 1, '--clsfr': 0, '--drop': 1, '--clsvec': 0, '--cls': 1}
    base, ext = [], {}
    i = 0
    while i < len(argv):
        if argv[i] in extra:
            n = extra[argv[i]]; ext[argv[i]] = argv[i + 1] if n else True; i += 1 + n
        else:
            base.append(argv[i]); i += 1
    # run gen826all's __main__ parsing on base args, capturing the build call
    cap = {}
    orig = gen826all.build
    def build(*a, **kw):
        r = orig(*a, **kw); cap['r'] = r; cap['a'] = a; cap['kw'] = kw; return r
    gen826all.build = build
    calls = []
    class RC(gen826all.CNF):
        def counter(self, lits, n):
            calls.append((len(self.cl), tuple(lits), n)); return super().counter(lits, n)
    gen826all.CNF = RC
    import io, contextlib
    buf = io.StringIO()
    sys.argv = ['gen826all.py'] + base
    src = open(gen826all.__file__).read()
    main_src = src[src.index("if __name__ == '__main__':"):]
    g = dict(gen826all.__dict__); g['__name__'] = '__main__'; g['build'] = build
    with contextlib.redirect_stdout(buf):
        exec(compile(main_src, gen826all.__file__, 'exec'), g)
    pts, lines, cnf = cap['r']; p, k, s = cap['a'][:3]; kw = cap['kw']
    idx = {P: i for i, P in enumerate(pts)}; X = lambda i: i + 1
    n0 = len(cnf.cl)
    if '--drop' in ext:
        assert kw.get('pcount') is False and not any(kw.get(o) for o in ('defect', 'out3', 'sec2tri', 'sec4cube', 'outcnt', 'stypes', 'D', 'n5max', 'v4min', 'outv4', 'tan', 't3'))
        assert cap['a'][3] is None, 'no --t4'
        N = len(pts)
        size_start = [c[0] for c in calls if len(c[1]) == N][-1]
        # the per-point loop makes exactly N counters (one per point, width k+1), the last N counter calls before |S|
        j = [i for i, c in enumerate(calls) if c[0] == size_start and len(c[1]) == N][-1]
        loop = calls[j - N:j]; assert all(len(c[1]) == p + 1 and c[2] == k + 1 for c in loop)
        pt_start = loop[0][0]
        assert pt_start < size_start
        drop = set(ext['--drop'].split(',')); keep = []
        for j, cl in enumerate(cnf.cl):
            g = 'pt' if pt_start <= j < size_start else ('size' if j >= size_start else 'base')
            if g not in drop: keep.append(cl)
        cnf.cl = keep
    if '--elz' in ext:
        Z = tuple(sorted(kw['l2']))
        for c in range(1, p):
            if c not in Z and tuple(sorted((z - c) % p for z in Z)) < Z:
                cnf.add([X(idx[norm((x, 1, c), p)]) for x in range(p)])
    if '--lx' in ext:
        m, Zm = ext['--lx'].split(':'); m = int(m); Zm = set(map(int, Zm.split(',')))
        assert kw['pencil'][m] == 4 and m not in (0, 1) and len(Zm) == 3 and 0 not in Zm
        for z in range(p):
            cnf.add([X(idx[(1, m, z)]) if z in Zm else -X(idx[(1, m, z)])])
    if '--clsfr' in ext:
        import itertools
        crank = class_rank(p); r1 = crank(kw['l1'])
        for L1p in sorted({f[1] for f in frames(kw['pencil'], p) if f != (p, 0, 1)} - {0}):
            ids = {pts[i][2]: i for i in lines[idx[norm((L1p, p - 1, 0), p)]] if pts[i][0] == 1}
            assert sorted(ids) == list(range(p))
            for a, b, c in itertools.combinations(range(p), 3):
                if crank((c - a) * pow(b - a, -1, p)) < r1: cnf.add([-X(ids[a]), -X(ids[b]), -X(ids[c])])
    if '--clsvec' in ext or '--cls' in ext:
        import itertools
        crank = class_rank(p); NC = len(t_classes(p))
        pen = kw['pencil']; K = [mu for mu in range(p) if pen[mu] == 4]
        ind = {}
        def cind(mu):   # one-hot class indicators of the 4-secant y = mu x (constants for L1, L2)
            if mu in ind: return ind[mu]
            if mu == 0: v = [r == crank(kw['l1']) for r in range(NC)]
            elif mu == 1: Z = sorted(kw['l2']); v = [r == crank((Z[2] - Z[0]) * pow(Z[1] - Z[0], -1, p)) for r in range(NC)]
            else:
                v = [cnf.new() for r in range(NC)]
                ids = {pts[i][2]: i for i in lines[idx[norm((mu, p - 1, 0), p)]] if pts[i][0] == 1}
                for a, b, c in itertools.combinations(range(1, p), 3):   # (1,mu,0) is on M1: not in S
                    cnf.add([-X(ids[a]), -X(ids[b]), -X(ids[c]), v[crank((c - a) * pow(b - a, -1, p))]])
                for r1, r2 in itertools.combinations(range(NC), 2): cnf.add([-v[r1], -v[r2]])
            ind[mu] = v; return v
        def lit(v, positive=True):  # v: bool constant or variable; returns None for 'clause satisfied', 0 for 'drop literal'
            if isinstance(v, bool): return None if v == positive else 0
            return v if positive else -v
        def clause(*ls):
            if any(l is None for l in ls): return
            cnf.add([l for l in ls if l != 0])
        if '--cls' in ext:
            m, r = map(int, ext['--cls'].split(':')); assert pen[m] == 4 and m > 1
            cnf.add([cind(m)[r]])
        if '--clsvec' in ext:
            order = [0, 1] + sorted(set(K) - {0, 1})
            for F in frames(pen, p):
                if F == (p, 0, 1): continue
                gi = moebius_inv(F, p)                 # x -> g^-1(x): new slope mu is the old line gi[mu]
                eq = True                              # 'prefix equal' (True = constant)
                for j, mu in enumerate(order):
                    A, B = cind(mu), cind(gi[mu])
                    for r in range(NC):
                        for r2 in range(r):            # eq and A = r and B = r2 < r: forbidden
                            clause(lit(eq, False), lit(A[r], False), lit(B[r2], False))
                    if j == len(order) - 1: break
                    ne = cnf.new()
                    for r in range(NC): clause(lit(eq, False), lit(A[r], False), lit(B[r], False), ne)
                    eq = ne
    if '--size2' in ext:
        K = {mu for mu, sz in kw['pencil'].items() if sz == 4}
        ex = [X(idx[(1, mu, z)]) for mu in range(p) if mu not in K for z in range(p)]
        e = s - 1 - 3 * k
        gg = cnf.counter(ex, e + 1)
        if e >= 1: cnf.add([gg[e - 1]])
        cnf.add([-gg[e]])
    w = sys.stdout.write
    w(buf.getvalue().splitlines()[0] + f" genh {sorted(ext.items())}\n")
    w(f"p cnf {cnf.n} {len(cnf.cl)}\n")
    for c in cnf.cl: w(" ".join(map(str, c)) + " 0\n")

if __name__ == '__main__':
    main(sys.argv[1:])
