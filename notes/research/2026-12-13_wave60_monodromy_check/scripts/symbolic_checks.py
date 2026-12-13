"""Exact (symbolic / combinatorial) checks for Lemmas M1, M2, N.

1. Normal form: sigma^s = kappa * gamma for the substitution of deepen2 §3.2 (exponent identity).
2. Discriminant of P_kappa(a) = kappa^v a^t - gamma^{v'} kappa^u a^s - gamma^{u'} (as a polynomial in a):
   up to a monomial in gamma, kappa it is LINEAR in gamma with root w*/kappa  ->  simple branch point,
   one double root (transposition).  Also checks the critical values of f(Z) = Z^t + Z^{t-s} over Q
   (pairwise distinct, nonzero) and their s-th powers = w*.
3. Newton polygon data at gamma = 0 and infinity: slopes, gap 1/t, lowest terms.
4. Lemma N combinatorial core: for all patterns (j_c) with j <= 2t + 1 (small t, s, e), all m in Z_e^j with
   sum m = 0 and  sum_{A-roots} m = 0 for every tuple of s-subsets  ->  list of solutions; compare with
   the statement (j <= 2t-1: only m = 0; j = 2t: two full curves, a / -a).
5. Characteristic p | t: the bracket of the discriminant loses its gamma-term (w* undefined), so the
   discriminant becomes a monomial: the only branch points are 0, infinity (both curves alike).
usage: python3 symbolic_checks.py
"""
import itertools
import sympy as sp


def egcd(a, b):
    if b == 0:
        return (1, 0)
    x, y = egcd(b, a % b)
    return (y, x - (a // b) * y)


def exps(s, t):
    X, Y = egcd(t - s, t)
    up, vp = X, -Y
    X, Y = egcd(s, t)
    v, u = X, -Y
    assert up * (t - s) - vp * t == 1 and s * v - t * u == 1
    return up, vp, u, v


def check_disc(s, t):
    g, k, a = sp.symbols('gamma kappa a', positive=True)
    up, vp, u, v = exps(s, t)
    b1 = -g ** vp * k ** u / k ** v
    b0 = -g ** up / k ** v
    x = sp.Symbol('x')
    # general formula (checked separately against sympy.discriminant) for x^t + b1 x^s + b0, gcd(s,t)=1
    D = (-1) ** (t * (t - 1) // 2) * b0 ** (s - 1) * (t ** t * b0 ** (t - s) - (-1) ** t * (t - s) ** (t - s) * s ** s * b1 ** t)
    # direct check on a numeric instance
    Ddirect = sp.discriminant(sp.expand((x ** t + b1 * x ** s + b0).subs({g: sp.Rational(3, 7), k: sp.Rational(5, 2)})), x)
    assert sp.simplify(Ddirect - D.subs({g: sp.Rational(3, 7), k: sp.Rational(5, 2)})) == 0
    br = sp.simplify(t ** t * b0 ** (t - s) - (-1) ** t * (t - s) ** (t - s) * s ** s * b1 ** t)
    br_norm = sp.simplify(br / b1 ** t)       # should be  t^t (-1)^s kappa gamma - (-1)^t (t-s)^{t-s} s^s
    wstar = sp.Rational((-1) ** (t - s) * s ** s * (t - s) ** (t - s), t ** t)
    lin = sp.expand(br_norm)
    poly = sp.Poly(lin, g)
    ok_lin = poly.degree() == 1 and sp.simplify(-poly.all_coeffs()[1] / poly.all_coeffs()[0] - wstar / k) == 0
    # critical values of f(Z) = Z^t + Z^{t-s}
    Z = sp.Symbol('Z')
    f = Z ** t + Z ** (t - s)
    crit = sp.Poly(t * Z ** s + (t - s), Z).nroots(n=40)
    vals = [sp.N(f.subs(Z, c), 40) for c in crit]
    distinct = all(abs(vals[i] - vals[j]) > 1e-20 for i in range(len(vals)) for j in range(i))
    nonzero = all(abs(vv) > 1e-20 for vv in vals)
    sth = all(abs(sp.N(vv ** s, 40) - sp.N(wstar, 40)) < 1e-25 for vv in vals)
    # Newton polygon at 0: points (0,u'), (s,v'), (t,0)
    gap = sp.Rational(up * (t - s), t) - vp
    nuA = sp.Rational(up - vp, s)
    nuB = sp.Rational(vp, t - s)
    low = (sp.gcd(up - vp, s) == 1) and (sp.gcd(vp, t - s) == 1) and (sp.gcd(up, t) == 1)
    return dict(ok_lin=ok_lin, distinct=distinct, nonzero=nonzero, sth_power_is_wstar=sth,
                gap=gap, diff=nuA - nuB, lowest_terms=low, sigma_exp=(s * v - t * u, up * (t - s) - vp * t))


def lemmaN_solutions(s, t, e, pattern):
    """all m (on marked roots) in Z_e^j with sum = 0 and the A-condition for every tuple of s-subsets."""
    k = len(pattern)
    j = sum(pattern)
    # roots of curve c: indices 0..t-1, the first j_c are marked
    subsets = list(itertools.combinations(range(t), s))
    sols = []
    for m in itertools.product(range(e), repeat=j):
        if sum(m) % e:
            continue
        # m per curve
        mm, pos = [], 0
        for jc in pattern:
            mm.append(list(m[pos:pos + jc]) + [0] * (t - jc))
            pos += jc
        ok = True
        # condition is additive over curves: sum_c sum_{A_c} m = 0 for all tuples <=> each curve's
        # A-sum is a constant r_c (independent of A_c) with sum_c r_c = 0
        consts = []
        for c in range(k):
            vals = {sum(mm[c][i] for i in A) % e for A in subsets}
            if len(vals) != 1:
                ok = False
                break
            consts.append(vals.pop())
        if ok and sum(consts) % e == 0:
            sols.append(m)
    return sols


def predicted(s, t, e, pattern, m):
    if not any(m):
        return True
    j = sum(pattern)
    if j != 2 * t or len(pattern) != 2 or pattern[0] != t or pattern[1] != t:
        # also patterns with extra non-full curves are excluded at j = 2t (they would need j > 2t)
        return False
    a, b = m[:t], m[t:]
    return len(set(a)) == 1 and len(set(b)) == 1 and (a[0] + b[0]) % e == 0


def main():
    print("## 1-3: normal form, discriminant, critical values, Newton polygons")
    for t in range(2, 9):
        for s in range(1, t):
            if sp.gcd(s, t) != 1:
                continue
            r = check_disc(s, t)
            print(f"(s,t)=({s},{t}) {r}")
            assert r['ok_lin'] and r['distinct'] and r['nonzero'] and r['sth_power_is_wstar']
            assert r['gap'] == sp.Rational(1, t) and r['diff'] == sp.Rational(1, s * (t - s)) and r['lowest_terms']
    print("## 4: Lemma N combinatorial core (brute force over Z_e^j)")
    tot_bad = 0
    for (s, t) in [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4)]:
        for e in (2, 3, 4, 5, 6):
            pats = set()
            for j in range(1, 2 * t + 2):
                for k in range(1, j + 1):
                    for pat in itertools.product(range(1, t + 1), repeat=k):
                        if sum(pat) == j and list(pat) == sorted(pat, reverse=True):
                            pats.add(pat)
            for pat in sorted(pats, key=lambda x: (sum(x), x)):
                if e ** sum(pat) > 3 * 10 ** 5:
                    continue
                sols = lemmaN_solutions(s, t, e, pat)
                j = sum(pat)
                if j <= 2 * t:
                    bad = [m for m in sols if not predicted(s, t, e, pat, m)]
                    missing = 0
                    if j == 2 * t and pat == (t, t):
                        missing = sum(1 for a in range(1, e) if tuple([a] * t + [(-a) % e] * t) not in sols)
                    if bad or missing:
                        tot_bad += 1
                        print(f"  MISMATCH (s,t)=({s},{t}) e={e} pattern={pat}: extra={bad[:3]} missing={missing}")
                elif len(sols) > 1:
                    print(f"  j=2t+1 (outside Lemma N): (s,t)=({s},{t}) e={e} pattern={pat}: "
                          f"{len(sols) - 1} nonzero solutions, e.g. {[m for m in sols if any(m)][:2]}")
    print(f"Lemma N combinatorial core: mismatches = {tot_bad}")
    print("## 5: characteristic p | t: discriminant bracket")
    for (s, t, p) in [(1, 3, 3), (2, 3, 3), (1, 5, 5), (2, 5, 5), (1, 6, 3), (1, 4, 2)]:
        g, k = sp.symbols('gamma kappa')
        up, vp, u, v = exps(s, t)
        coeff_gamma = t ** t                       # coefficient of the gamma-term of the bracket
        const = (-1) ** t * (t - s) ** (t - s) * s ** s
        print(f"(s,t)=({s},{t}) char {p}: t^t mod p = {coeff_gamma % p}, constant term mod p = {const % p} "
              f"-> bracket is a nonzero constant: disc = unit * gamma-monomial, no finite branch point other than 0"
              if coeff_gamma % p == 0 and const % p != 0 else f"(s,t)=({s},{t}) char {p}: other")


if __name__ == "__main__":
    main()
