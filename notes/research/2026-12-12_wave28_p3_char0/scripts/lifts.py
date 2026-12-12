# Lifts of stored cap-4 blocking sets S in PG(2,q) to characteristic 0, and how many 4-lines survive.
# Requires sympy.
#  (A) Teichmueller lift: omega(0)=0, omega(g^k)=zeta_{q-1}^k (multiplicative, so well defined on P^2).
#      Collinearity in C <=> the 6-term +-sum of roots of unity vanishes <=> its polynomial is 0 mod Phi_{q-1}.
#  (B) "Real lift": F_q = Z[a]/(p, f(a)) with f in Z[x] monic, f = IRRED mod p and f having only real roots
#      (f = x for q prime). Coordinates lifted to centred digits in {-(p-1)/2..(p-1)/2} (p odd) or {0,1} (p = 2);
#      collinearity tested exactly in Z[x]/(f). Composed with random projectivities of PG(2,q) (best over trials).
# Every char-0 collinearity reduces to a char-p collinearity, so each lifted line lives inside an S-line; we
# split every S-line into its char-0 lines and get the char-0 profile t_k^0.
import sys, random, itertools
from common import load_sets, sec_lines
from sympy import cyclotomic_poly, Poly, symbols

X = symbols('x')
_phi = {}
def phi(N):
    if N not in _phi:
        _phi[N] = [int(c) for c in Poly(cyclotomic_poly(N, X), X).all_coeffs()]  # high->low
    return _phi[N]

def polymod_zero(coeffs_low, N):
    """coeffs_low: list length N (exponents mod N). Return True iff sum c_e x^e == 0 mod Phi_N."""
    f = phi(N); d = len(f) - 1
    r = list(coeffs_low)
    for k in range(len(r) - 1, d - 1, -1):
        c = r[k]
        if c:
            for i in range(d + 1):
                r[k - i] -= c * f[i]
    return all(v == 0 for v in r[:d])

PERMS = [((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1), ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)]

def teich_collinear(F, pts):
    N = F.q - 1; co = [0] * N
    for perm, sg in PERMS:
        es = 0
        for r in range(3):
            v = pts[r][perm[r]]
            if v == 0: break
            es += F.log[v]
        else:
            co[es % N] += sg
    return polymod_zero(co, N)

REALF = {8: [1, -3, 0, 1], 16: [1, 1, -4, 0, 1], 9: [-1, 2, 1], 27: [1, -4, 0, 1]}  # low->high, monic, all roots real
def real_lift_elem(F, a):
    p, h = F.p, F.h
    dig = [(a // p ** i) % p for i in range(h)]
    if p > 2: dig = [d - p if d > p // 2 else d for d in dig]
    return dig
def rmul(a, b, f):
    h = len(f) - 1; C = [0] * (2 * h - 1) if h > 0 else [0]
    for i, x in enumerate(a):
        for j, y in enumerate(b): C[i + j] += x * y
    for d in range(len(C) - 1, h - 1, -1):
        c = C[d]
        if c:
            for i in range(h + 1): C[d - h + i] -= c * f[i]
    return C[:h]
def real_collinear(pts, f):
    h = len(f) - 1; tot = [0] * h
    for perm, sg in PERMS:
        t = pts[0][perm[0]]
        t = rmul(rmul(t, pts[1][perm[1]], f), pts[2][perm[2]], f)
        for i in range(h): tot[i] += sg * t[i]
    return all(v == 0 for v in tot)

def split_line(pts, coll):
    """Partition the points of one S-line into char-0 lines (maximal collinear classes). Return list of sizes>=2
    and the number of pairs on no char-0 line with a third point."""
    n = len(pts); classes = []
    # collinear classes: union pairs that are in a common lifted collinear triple
    lines = []
    for a, b in itertools.combinations(range(n), 2):
        members = {a, b}
        for c in range(n):
            if c not in members and coll(pts[a], pts[b], pts[c]): members.add(c)
        fm = frozenset(members)
        if fm not in lines: lines.append(fm)
    return [len(l) for l in lines]

def profile0(lines_pts, coll):
    t = {}
    for pts in lines_pts:
        for k in split_line(pts, coll): t[k] = t.get(k, 0) + 1
    return t

def apply(F, M, v):
    return tuple(F.add[F.add[F.mul[M[i][0]][v[0]]][F.mul[M[i][1]][v[1]]]][F.mul[M[i][2]][v[2]]] for i in range(3))
def det3(F, M):
    def m(a, b): return F.mul[a][b]
    def s(a, b): return F.add[a][F.neg[b]]
    a = m(M[0][0], s(m(M[1][1], M[2][2]), m(M[1][2], M[2][1])))
    b = m(M[0][1], s(m(M[1][0], M[2][2]), m(M[1][2], M[2][0])))
    c = m(M[0][2], s(m(M[1][0], M[2][1]), m(M[1][1], M[2][0])))
    return F.add[s(a, b)][c]

def main():
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    rng = random.Random(1159)
    seen = set()
    print('label q s t4 | teich: t2 t3 t4 kept4 | real(best of %d charts): t2 t3 t4 kept4 melchior_ok' % trials)
    for lab, q, g, S in load_sets():
        F = g.F
        L = sec_lines(g, S)
        if max(len(l) for l in L) > 4: continue
        prof = {}
        for l in L: prof[len(l)] = prof.get(len(l), 0) + 1
        key = (q, len(S), tuple(sorted(prof.items())))
        if key in seen: continue  # same profile already reported (sets are mostly equivalent)
        seen.add(key)
        t4 = prof.get(4, 0)
        Lp = [[g.P[i] for i in l] for l in L]
        tt = profile0(Lp, lambda a, b, c: teich_collinear(F, (a, b, c)))
        f = REALF.get(q, [0, 1])
        best = None
        for tr in range(trials):
            if tr == 0: M = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
            else:
                while True:
                    M = [[rng.randrange(q) for _ in range(3)] for _ in range(3)]
                    if det3(F, M): break
            Lr = [[[real_lift_elem(F, c) for c in apply(F, M, v)] for v in pts] for pts in Lp]
            tr_ = profile0(Lr, lambda a, b, c: real_collinear((a, b, c), f))
            if best is None or tr_.get(4, 0) > best.get(4, 0): best = tr_
        mel = best.get(2, 0) >= 3 + best.get(4, 0)
        print(lab, q, len(S), t4, '|', tt.get(2, 0), tt.get(3, 0), tt.get(4, 0), '%.3f' % (tt.get(4, 0) / max(t4, 1)),
              '|', best.get(2, 0), best.get(3, 0), best.get(4, 0), '%.3f' % (best.get(4, 0) / max(t4, 1)), mel, flush=True)

if __name__ == '__main__':
    main()
