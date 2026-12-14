"""Multi-centre joint relaxation R(q, centres, profile, d) of the (1..4)-set problem in PG(2,q).

Unknowns: x_P in {0,1} for EVERY point P (exact incidence everywhere: every grid point of every pair of
centres is a variable, so the triangle grid of any three centres is exact).

Exact part:   every line through at least one centre ("exact line") has 1 <= n_L <= 4.
Profile part: the first centre c1 carries a prescribed pencil profile (U2, U3, or a list of (sigma, a));
              optionally (variant B) every other centre carries a profile from a given list.
Far part:     lines through no centre ("far lines") are NOT constrained individually.  For every point P
              let F_P be the far lines through P.  Tier d imposes, for each polynomial p in a list POLYS[d],
                    sum_{L in F_P} p(n_L) >= 0                                     (per-point aggregate)
              where p >= 0 on {1,2,3,4}.  d = 1: p in {n-1, 4-n} (per-point first moment / identity);
              d = 2: adds (n-1)(4-n) (per-point second moment); d = 3: the four Lagrange polynomials of the
              nodes 1..4 (equivalently: a nonnegative virtual load distribution b_P on {1,2,3,4} with the same
              moments 0..3 as the true far loads through P); d = 4: exact (every far line in [1,4]).
              Tier 0: nothing on far lines.
Every tier is implied by the exact problem, and tier d+1 implies tier d; more centres imply fewer centres.
The model is a 0/1 linear program: C(n,2) and C(n,3) are expanded as sums of pair/triple products with full
linearised equivalences, so it can be written as OPB and certified with RoundingSat + VeriPB."""
import itertools
from fractions import Fraction
from plane import Plane


def binom_coeffs(vals):
    """Polynomial of degree <= 3 given by values at n = 0,1,2,3 -> coefficients in the basis 1, n, C(n,2), C(n,3)."""
    f = list(vals)
    c = []
    for _ in range(4):
        c.append(f[0])
        f = [f[i + 1] - f[i] for i in range(len(f) - 1)]
    return c  # c0 + c1*n + c2*C(n,2) + c3*C(n,3)


def poly_vals(fn):
    return [fn(n) for n in range(4)]


def lag(l):
    def fn(n):
        v = Fraction(1)
        for m in (1, 2, 3, 4):
            if m != l:
                v *= Fraction(n - m, l - m)
        return v
    return fn


POLYS = {
    0: [],
    1: [lambda n: n - 1, lambda n: 4 - n],
    2: [lambda n: n - 1, lambda n: 4 - n, lambda n: (n - 1) * (4 - n)],
    3: [lag(1), lag(2), lag(3), lag(4)],
}


def evalp(c, n):
    from math import comb
    return c[0] + c[1] * n + c[2] * comb(n, 2) + c[3] * comb(n, 3)


def profiles(q, Vmax=None):
    """All pencil profiles (sigma, a1..a4) with sum a = q+1; Vsum = sum (n_L - mu)^2 with mu = mean."""
    out = []
    for sig in (0, 1):
        for a in itertools.product(range(q + 2), repeat=4):
            if sum(a) != q + 1:
                continue
            tot = sum((k + 1) * a[k] for k in range(4))
            sq = sum((k + 1) ** 2 * a[k] for k in range(4))
            V = Fraction(sq) - Fraction(tot * tot, q + 1)
            if Vmax is not None and V >= Vmax:
                continue
            s = tot - q * sig
            out.append((sig, a, s, V))
    return out


class Model:
    def __init__(self):
        self.nv = 0
        self.rows = []  # (list of (coef, var)), rhs, label : sum coef*var >= rhs

    def new(self):
        self.nv += 1
        return self.nv

    def ge(self, terms, rhs, lab=""):
        d = {}
        for c, v in terms:
            if c:
                d[v] = d.get(v, 0) + c
        terms = [(c, v) for v, c in d.items() if c]
        self.rows.append((terms, rhs, lab))

    def eq(self, terms, rhs, lab=""):
        self.ge(terms, rhs, lab)
        self.ge([(-c, v) for c, v in terms], -rhs, lab)

    def write_opb(self, fn):
        with open(fn, "w") as f:
            f.write(f"* #variable= {self.nv} #constraint= {len(self.rows)} #equal= 0 intsize= 8\n")
            for terms, rhs, lab in self.rows:
                f.write(" ".join(f"{'+' if c > 0 else '-'}{abs(c)} x{v}" for c, v in terms) + f" >= {rhs} ;\n")


def build(q, centres, prof="U2", d=1, other_prof=None, units_in=(), units_out=(), P=None, unary=False):
    """centres: list of point indices; prof: 'U2' | 'U3' | 'free' | list of allowed (sig, a) for centres[0].
    other_prof: None or list of allowed (sig, a) for every other centre (variant B)."""
    if P is None:
        P = Plane(q)
    M = Model()
    X = [M.new() for _ in range(P.N)]  # x_P = var P+1
    exact = set()
    for c in centres:
        exact.update(P.through[c])
    for j in sorted(exact):
        t = [(1, X[i]) for i in P.L[j]]
        M.ge(t, 1, f"LB:{j}")
        M.ge([(-1, v) for _, v in t], -4, f"UB:{j}")

    def impose(c, allowed, tag):
        if allowed == "free":
            return
        if allowed == "U2":
            allowed = [(0, (0, q + 1, 0, 0))]
        elif allowed == "U3":
            allowed = [(1, (0, 0, q + 1, 0))]
        if len(allowed) == 1:
            sig, a = allowed[0][:2]
            M.ge([(1 if sig else -1, X[c])], 1 if sig else 0, f"{tag}sig")
            if sum(1 for k in a if k) == 1:
                k = [i for i in range(4) if a[i]][0] + 1
                for j in P.through[c]:
                    M.eq([(1, X[i]) for i in P.L[j]], k, f"{tag}E:{j}")
                return
        # general: indicators e[j][k], profile choice f[pi]
        f = [M.new() for _ in allowed]
        M.eq([(1, v) for v in f], 1, f"{tag}f")
        M.eq([(1, X[c])] + [(-pi[0], v) for pi, v in zip(allowed, f)], 0, f"{tag}sig")
        e = {}
        for j in P.through[c]:
            ev = [M.new() for _ in range(4)]
            e[j] = ev
            M.eq([(1, v) for v in ev], 1, f"{tag}e1:{j}")
            M.eq([(1, X[i]) for i in P.L[j]] + [(-(k + 1), ev[k]) for k in range(4)], 0, f"{tag}el:{j}")
        for k in range(4):
            M.eq([(1, e[j][k]) for j in P.through[c]] + [(-pi[1][k], v) for pi, v in zip(allowed, f)], 0,
                 f"{tag}a{k + 1}")

    impose(centres[0], prof, "C0")
    if other_prof is not None:
        for t, c in enumerate(centres[1:]):
            impose(c, other_prof, f"C{t + 1}")
    for i in units_in:
        M.ge([(1, X[i])], 1, f"in:{i}")
    for i in units_out:
        M.ge([(-1, X[i])], 0, f"out:{i}")

    far = [j for j in range(P.N) if j not in exact]
    if d >= 4:
        for j in far:
            t = [(1, X[i]) for i in P.L[j]]
            M.ge(t, 1, f"LB:{j}")
            M.ge([(-1, v) for _, v in t], -4, f"UB:{j}")
        return M, P, X, exact, far
    if unary:
        # unary encoding: y[j][t] = [n_L >= t], t = 1..q+1, sum_t y = n_L, y_t >= y_{t+1};
        # p(n) = p(0) + sum_t (p(t) - p(t-1)) y_t  (exact for every integer polynomial table)
        Y = {}
        for j in far:
            ys = [M.new() for _ in range(q + 1)]
            M.eq([(1, X[i]) for i in P.L[j]] + [(-1, v) for v in ys], 0, f"un:{j}")
            for t in range(q):
                M.ge([(1, ys[t]), (-1, ys[t + 1])], 0)
            Y[j] = ys
        for pi, fn in enumerate(POLYS[d]):
            vals = [Fraction(fn(v)) for v in range(q + 2)]
            den = 6 if any(v.denominator > 1 for v in vals) else 1
            vals = [int(v * den) for v in vals]
            for i in range(P.N):
                FP = [j for j in P.through[i] if j not in exact]
                if not FP:
                    continue
                terms = []
                for j in FP:
                    terms += [(vals[t + 1] - vals[t], Y[j][t]) for t in range(q + 1)]
                M.ge(terms, -vals[0] * len(FP), f"PP{pi}:{i}")
        return M, P, X, exact, far
    polys = [binom_coeffs(poly_vals(fn)) for fn in POLYS[d]]
    # scale to integers
    polys2 = []
    for c in polys:
        den = 1
        for v in c:
            den = den * Fraction(v).denominator // __import__("math").gcd(den, Fraction(v).denominator)
        polys2.append([int(Fraction(v) * den) for v in c])
    need2 = any(c[2] for c in polys2)
    need3 = any(c[3] for c in polys2)
    Z, T = {}, {}
    for j in far:
        pts = P.L[j]
        if need2:
            zs = []
            for a, b in itertools.combinations(pts, 2):
                z = M.new()
                M.ge([(1, X[a]), (-1, z)], 0)
                M.ge([(1, X[b]), (-1, z)], 0)
                M.ge([(1, z), (-1, X[a]), (-1, X[b])], -1)
                zs.append(z)
            Z[j] = zs
        if need3:
            ts = []
            for a, b, c in itertools.combinations(pts, 3):
                t = M.new()
                for u in (a, b, c):
                    M.ge([(1, X[u]), (-1, t)], 0)
                M.ge([(1, t), (-1, X[a]), (-1, X[b]), (-1, X[c])], -2)
                ts.append(t)
            T[j] = ts
    for i in range(P.N):
        FP = [j for j in P.through[i] if j not in exact]
        if not FP:
            continue
        for pi, c in enumerate(polys2):
            terms = []
            rhs = -c[0] * len(FP)
            for j in FP:
                terms += [(c[1], X[u]) for u in P.L[j]]
                if c[2]:
                    terms += [(c[2], z) for z in Z[j]]
                if c[3]:
                    terms += [(c[3], t) for t in T[j]]
            M.ge(terms, rhs, f"PP{pi}:{i}")
    return M, P, X, exact, far


def check(P, x, centres, prof, d, exact, far, other_prof=None, units_in=(), units_out=()):
    """Independent re-check of a 0/1 point vector against the relaxation. Returns (ok, info)."""
    from math import comb
    load = [sum(x[i] for i in P.L[j]) for j in range(P.N)]
    for j in exact:
        if not 1 <= load[j] <= 4:
            return False, f"exact line {j} load {load[j]}"

    def prof_of(c):
        a = [0, 0, 0, 0]
        for j in P.through[c]:
            a[load[j] - 1] += 1
        return (x[c], tuple(a))

    def okprof(c, allowed):
        if allowed == "free":
            return True
        if allowed == "U2":
            allowed = [(0, (0, P.q + 1, 0, 0))]
        if allowed == "U3":
            allowed = [(1, (0, 0, P.q + 1, 0))]
        return prof_of(c) in [(pi[0], tuple(pi[1])) for pi in allowed]

    if not okprof(centres[0], prof):
        return False, "profile c0"
    if other_prof is not None:
        for c in centres[1:]:
            if not okprof(c, other_prof):
                return False, f"profile {c}"
    for i in units_in:
        if not x[i]:
            return False, "unit"
    for i in units_out:
        if x[i]:
            return False, "unit"
    if d >= 4:
        for j in far:
            if not 1 <= load[j] <= 4:
                return False, "far exact"
    else:
        fns = POLYS[d]
        for i in range(P.N):
            FP = [j for j in P.through[i] if j not in exact]
            for fn in fns:
                if sum(fn(load[j]) for j in FP) < 0:
                    return False, f"point {i}"
    bad = sorted(load[j] for j in far if not 1 <= load[j] <= 4)
    return True, {"s": sum(x), "far_bad": len(bad), "far_bad_loads": bad,
                  "far_hist": {v: sum(1 for j in far if load[j] == v) for v in sorted(set(load[j] for j in far))}}
