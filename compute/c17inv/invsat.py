#!/usr/bin/env python3
r"""Cap-C blocking sets of PG(2,q) invariant under a fixed element g of order 2 or 3, with centraliser-based
case splitting (W61-exact).

Classes handled (q odd):
  inv : g = diag(1,1,-1), the homology with centre P = (0:0:1) and axis l: z = 0 (every involution of PGL(3,q),
        q odd, is conjugate to it).
  hom3: g = diag(1,1,w), w a primitive cube root of 1 (q = 1 mod 3): homology of order 3, centre P, axis l
        (added in the deepening; the case split is literally that of inv).
  nst3: g = M (+) 1 with M = companion of x^2+x+1 (order 3, irreducible iff q = 2 mod 3); fixes P = (0:0:1) and l: z = 0,
        acts on l without fixed points.  For q prime, q = 2 mod 3, this is the only class of elements of order 3.
Case split: H = { diag(B,1) : B in C_GL2(block) } commutes with g and fixes P and l.  S cap l is a union of g-orbits
on l with 1..C points; it is replaced by an H-orbit representative T.  P in S or not is a second split bit.
Kernel break: K = { diag(cI,1) } <= H fixes l pointwise; on the line m = P R (R the first point of T) K acts
transitively on the g-orbits of m \ {P,R} (checked below), so WLOG: if S meets m \ {P,R} then S contains orbit o0.
Every WLOG step maps g-invariant cap-C blocking sets to g-invariant cap-C blocking sets, so
  (exists g-invariant cap-C set)  <=>  (some case CNF is SAT).
usage: invsat.py q C cls outdir           -> writes one CNF per case, prints JSON list of cases
"""
import sys, os, json, itertools

def field(q):
    """GF(q), q = p^k <= 27: elements 0..q-1 (base-p digits = poly coeffs), returns (add, mul, neg, inv) tables."""
    p = next(r for r in range(2, q + 1) if q % r == 0); k = 0; t = q
    while t > 1: t //= p; k += 1
    if k == 1:
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
    else:
        mod = {9: [1, 0, 1], 27: [2, 2, 0, 1]}[q]       # x^2+1 over F3 ; x^3+2x+2 over F3 (both irreducible)
        dig = lambda a: [(a // p ** i) % p for i in range(k)]
        und = lambda v: sum(c * p ** i for i, c in enumerate(v))
        add = [[und([(x + y) % p for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)]
        def pm(a, b):
            r = [0] * (2 * k - 1)
            for i, x in enumerate(dig(a)):
                for j, y in enumerate(dig(b)): r[i + j] = (r[i + j] + x * y) % p
            for d in range(2 * k - 2, k - 1, -1):
                c = r[d]
                if c:
                    for i in range(k + 1): r[d - k + i] = (r[d - k + i] - c * mod[i]) % p
            return und(r[:k])
        mul = [[pm(a, b) for b in range(q)] for a in range(q)]
    neg = [next(b for b in range(q) if add[a][b] == 0) for a in range(q)]
    inv = [None] + [next(b for b in range(q) if mul[a][b] == 1) for a in range(1, q)]
    assert sum(1 for a in range(1, q) for b in range(1, q) if mul[a][b] == 0) == 0, 'not a field'
    return add, mul, neg, inv

class Plane:
    def __init__(s, q):
        s.q = q; s.add, s.mul, s.neg, s.inv = field(q)
        s.pts = sorted({s.norm(v) for v in itertools.product(range(q), repeat=3) if any(v)})
        s.idx = {P: i for i, P in enumerate(s.pts)}
        s.lines = [[i for i, P in enumerate(s.pts) if s.dot(L, P) == 0] for L in s.pts]
        s.on = [[] for _ in s.pts]
        for j, L in enumerate(s.lines):
            for i in L: s.on[i].append(j)
    def dot(s, a, b):
        r = 0
        for x, y in zip(a, b): r = s.add[r][s.mul[x][y]]
        return r
    def norm(s, v):
        for x in v:
            if x:
                i = s.inv[x]; return tuple(s.mul[y][i] for y in v)
    def apply(s, A, P):
        return s.idx[s.norm([s.dot(A[r], P) for r in range(3)])]
    def perm(s, A):
        return [s.apply(A, P) for P in s.pts]

def orbits(perms, n):
    lab = [-1] * n; k = 0
    for i in range(n):
        if lab[i] < 0:
            st = [i]; lab[i] = k
            while st:
                x = st.pop()
                for p in perms:
                    if lab[p[x]] < 0: lab[p[x]] = k; st.append(p[x])
            k += 1
    return lab, k

def setup(q, cls):
    G = Plane(q); F = G
    one, zero, m1 = 1, 0, F.neg[1]
    if cls == 'inv':
        g = [[1, 0, 0], [0, 1, 0], [0, 0, m1]]
        blocks = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(q), repeat=4)
                  if F.add[F.mul[a][d]][F.neg[F.mul[b][c]]] != 0]
    elif cls == 'hom3':   # deepening: homology of order 3, needs q = 1 mod 3 (q prime); same centraliser blocks as inv
        w = next(x for x in range(2, q) if F.mul[x][F.mul[x][x]] == 1)
        g = [[1, 0, 0], [0, 1, 0], [0, 0, w]]
        blocks = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(q), repeat=4)
                  if F.add[F.mul[a][d]][F.neg[F.mul[b][c]]] != 0]
    elif cls == 'nst3':
        Mb = ((0, m1), (1, m1))
        g = [[0, m1, 0], [1, m1, 0], [0, 0, 1]]
        # centraliser of Mb in GL2: a I + b Mb, nonzero
        blocks = []
        for a, b in itertools.product(range(q), repeat=2):
            B = ((a, F.mul[b][m1]), (b, F.add[a][F.mul[b][m1]]))
            if F.add[F.mul[B[0][0]][B[1][1]]][F.neg[F.mul[B[0][1]][B[1][0]]]] != 0: blocks.append(B)
    else:
        raise ValueError(cls)
    gp = G.perm(g)
    gg = [gp[gp[i]] for i in range(len(gp))]
    assert any(gp[i] != i for i in range(len(gp)))
    order = 2 if all(gg[i] == i for i in range(len(gp))) else 3
    assert order == (2 if cls == 'inv' else 3)
    if order == 3: assert all(gp[gg[i]] == i for i in range(len(gp)))
    H = [[[B[0][0], B[0][1], 0], [B[1][0], B[1][1], 0], [0, 0, 1]] for B in blocks]
    for h in H[::max(1, len(H) // 40)]:   # sanity: commutes with g
        hp = G.perm(h)
        assert all(hp[gp[i]] == gp[hp[i]] for i in range(len(gp)))
    return G, g, gp, H

def onl(G, h, lpts):
    return {i: G.apply(h, G.pts[i]) for i in lpts}

def cases(q, C, cls, lex=False):
    G, g, gp, H = setup(q, cls)
    n = len(G.pts)
    P = G.idx[(0, 0, 1)]; l = G.idx[(0, 0, 1)]   # line z=0 has dual coords (0,0,1)
    lpts = G.lines[l]
    lab, no = orbits([gp], n)
    lorb = sorted({lab[i] for i in lpts})
    osz = {o: sum(1 for i in range(n) if lab[i] == o) for o in range(no)}
    # admissible T: unions of g-orbits on l with 1..C points
    Ts = []
    for r in range(1, len(lorb) + 1):
        for comb in itertools.combinations(lorb, r):
            if 1 <= sum(osz[o] for o in comb) <= C: Ts.append(frozenset(i for i in lpts if lab[i] in comb))
    # H-orbit representatives of T
    Hl = {}
    for h in H:
        key = tuple(G.apply(h, G.pts[i]) for i in lpts)
        Hl.setdefault(key, h)          # one lift per action on l (kernel K added separately)
    Hl = list(Hl.items())
    pos = {i: a for a, i in enumerate(lpts)}
    seen = set(); reps = []
    for T in Ts:
        if T in seen: continue
        reps.append(T)
        for key, h in Hl: seen.add(frozenset(key[pos[i]] for i in T))
    # kernel K = diag(cI,1)
    Kp = [G.perm([[c, 0, 0], [0, c, 0], [0, 0, 1]]) for c in range(1, q)]
    out = []
    for T in reps:
        R = min(T)
        # line through P and R
        m = next(j for j in G.on[P] if R in G.lines[j])
        rest = [i for i in G.lines[m] if i not in (P, R)]
        rorb = sorted({lab[i] for i in rest})
        # check K transitive on the g-orbits of rest (each K element maps rest to rest)
        o0 = lab[rest[0]]
        img = {lab[kp[rest[0]]] for kp in Kp}
        assert all(all(kp[i] in rest for i in rest) for kp in Kp) and img == set(rorb), 'kernel break invalid'
        resid = None
        if lex:   # residual group H_T = (lifts fixing T setwise) x K, as permutations of the orbit variables
            Ks = [[[c, 0, 0], [0, c, 0], [0, 0, 1]] for c in range(1, q)]
            rep = {}
            for i in range(n): rep.setdefault(lab[i], i)
            resid = set()
            for key, h in Hl:
                if frozenset(key[pos[i]] for i in T) != T: continue
                for kk in Ks:
                    hk = [[G.mul[h[r][c2]][kk[c2][c2]] for c2 in range(3)] for r in range(3)]   # h * diag(c,c,1)
                    hp = G.perm(hk)
                    sg = tuple(lab[hp[rep[o]]] for o in range(no))
                    resid.add(sg)
            resid.discard(tuple(range(no)))
            resid = sorted(resid)
        for Pin in (0, 1):
            out.append(dict(T=sorted(T), Pin=Pin, m=m, o0=o0, rorb=rorb, resid=resid))
    return G, lab, no, l, P, out

def cnf_for(G, lab, no, l, P, case, C, extra_lex=True):
    n = len(G.pts)
    cls = []
    var = lambda o: o + 1
    lset = set(G.lines[l])
    for i in G.lines[l]:
        cls.append([var(lab[i])] if i in case['T'] else [-var(lab[i])])
    cls.append([var(lab[P])] if case['Pin'] else [-var(lab[P])])
    if case.get('resid') is None:
        for o in case['rorb']:
            if o != case['o0']: cls.append([-var(o), var(case['o0'])])
    # line orbits (one representative per g-orbit of lines: lines are permuted like their dual points)
    nv = no; seenL = set()
    gp = None
    for j, L in enumerate(G.lines):
        key = frozenset(lab[i] for i in L), tuple(sorted(lab[i] for i in L))
        if key[1] in seenL: continue
        seenL.add(key[1])
        lits = [var(lab[i]) for i in L]
        cls.append(sorted(set(lits)))
        k = len(lits)
        s = [[0] * C for _ in range(k)]
        for a in range(k):
            for b in range(C): nv += 1; s[a][b] = nv
        for a in range(k):
            x = lits[a]
            cls.append([-x, s[a][0]])
            if a > 0:
                for b in range(C): cls.append([-s[a - 1][b], s[a][b]])
                for b in range(1, C): cls.append([-x, -s[a - 1][b - 1], s[a][b]])
                cls.append([-x, -s[a - 1][C - 1]])
    if case.get('resid'):
        # lex-leader: x <=_lex x o sigma for every sigma in the residual group (sound: it is a group of symmetries
        # of the case formula, and the lex-least member of an orbit of solutions satisfies all constraints)
        for sg in case['resid']:
            e_prev = None
            for i in range(no):
                j = sg[i]
                if j == i: continue
                x, y = var(i), var(j)
                pre = [] if e_prev is None else [-e_prev]
                cls.append(pre + [-x, y])
                nv += 1; e = nv
                cls.append(pre + [-x, -y, e]); cls.append(pre + [x, y, e])
                e_prev = e
            # (the trailing auxiliaries only enforce later positions; no final clause needed)
    return nv, cls

if __name__ == '__main__':
    q, C, cl, outdir = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
    os.makedirs(outdir, exist_ok=True)
    lex = len(sys.argv) > 5 and sys.argv[5] == 'lex'
    G, lab, no, l, P, cs = cases(q, C, cl, lex)
    res = []
    for k, c in enumerate(cs):
        nv, cls = cnf_for(G, lab, no, l, P, c, C)
        fn = os.path.join(outdir, f'q{q}_C{C}_{cl}_case{k:02d}.cnf')
        with open(fn, 'w') as f:
            f.write(f'p cnf {nv} {len(cls)}\n')
            for x in cls: f.write(' '.join(map(str, x)) + ' 0\n')
        res.append(dict(case=k, file=os.path.basename(fn), T=[G.pts[i] for i in c['T']], Pin=c['Pin'],
                        orbits=no, vars=nv, clauses=len(cls)))
    print(json.dumps(dict(q=q, C=C, cls=cl, point_orbits=no, ncases=len(cs), cases=res)))
