"""Explicit constants for the Closure Lemma (memo Theorems A, B, C).

Theorem A (all J, exact inclusion-exclusion): error terms
  |j|=1,2 : elementary (Weil/Aubry-Perret on the curves, incidence bookkeeping)
  |j|>=3  : Cafure-Matera explicit Lang-Weil on W_j, delta_j <= prod (2 d_i)^{j_i},
            plus bad lines <= sum d_i^2 (p+1), each carrying <= prod d_i^{j_i} tuples.
Theorem B (Bonferroni truncation at odd J0, degree-uniform).
Theorem C (conics, character sums).
"""
import itertools
import math
import sys


def der_ratio(d):
    return sum((-1) ** j / math.factorial(j) for j in range(d + 1))


def jfact(j):
    r = 1
    for x in j:
        r *= math.factorial(x)
    return r


def thmA_error(p, degs, Jmax=None):
    """Upper bound for |skew_nv_aff - sigma p^2| (Theorem A). Returns (bound, valid) where valid means
    p > 6 delta_j^2 for every |j|>=3 used. Jmax: if given, only j with |j|<=Jmax are used (Theorem B)."""
    k = len(degs)
    sq = math.sqrt(p)
    eps = [(d - 1) * (d - 2) * sq + d + 1 for d in degs]  # |N_aff - p|
    Nmax = [p + e for e in eps]
    tot = 0.0
    valid = True
    ranges = [range(0, d + 1) for d in degs]
    badlines = sum(d * d for d in degs) * (p + 1)
    for j in itertools.product(*ranges):
        J = sum(j)
        if J == 0:
            continue
        if Jmax is not None and J > Jmax:
            continue
        if J == 1:
            i = j.index(1)
            tot += p * eps[i]
        elif J == 2:
            idx = [i for i in range(k) if j[i] > 0]
            if len(idx) == 2:
                i, l = idx
                dev = p * (eps[i] + eps[l]) + eps[i] * eps[l]
                tot += dev + degs[l] * Nmax[i] + (p - 1) * degs[i] * degs[l]
            else:
                i = idx[0]
                # |C(N,2) - p^2/2| <= (p*eps + eps^2/2 + N/2) ; plus vertical pairs N(d-1)/2
                tot += p * eps[i] + eps[i] ** 2 / 2 + Nmax[i] / 2 + Nmax[i] * (degs[i] - 1) / 2
        else:
            delta = 1
            prodd = 1
            for d, x in zip(degs, j):
                delta *= (2 * d) ** x
                prodd *= d ** x
            if p <= 6 * delta * delta:
                valid = False
            tot += ((delta - 1) * (delta - 2) * p ** 1.5 + 5 * delta ** (13 / 3) * p + badlines * prodd) / jfact(j)
    return tot, valid


def sigma(degs):
    s = 1.0
    for d in degs:
        s *= der_ratio(d)
    return s


def bonferroni_main(degs, J0):
    """sum_{J<=J0} (-1)^J e_J, e_J = sum_{|j|=J, j_i<=d_i} 1/j!"""
    tot = 0.0
    for j in itertools.product(*[range(0, d + 1) for d in degs]):
        if sum(j) <= J0:
            tot += (-1) ** sum(j) / jfact(j)
    return tot


def closure_ok(p, degs, Efrac=0.5, Jmax=None):
    """Does Theorem A (or B with Jmax) certify: skew lines > |E|(p+1) for |E| = Efrac*sigma*p ?"""
    s = sigma(degs) if Jmax is None else bonferroni_main(degs, Jmax)
    err, valid = thmA_error(p, degs, Jmax)
    skew_lb = s * p * p - err - sum(degs) * p
    k = len(degs); D = max(degs); C = sum(degs)  # line components: <= C points each; non-abs-irr: <= D^2/4
    return valid and skew_lb > (Efrac * sigma(degs) * p + k * (C + D * D)) * (p + 1)


def p1(degs, Efrac=0.5, Jmax=None):
    """smallest p (power of 2 grid, then bisection on reals) from which closure_ok holds (monotone tail)."""
    lo = 10.0
    hi = 10.0
    while not closure_ok(hi, degs, Efrac, Jmax):
        hi *= 2
        if hi > 1e80:
            return float('inf')
    lo = hi / 2
    for _ in range(60):
        mid = (lo + hi) / 2
        if closure_ok(mid, degs, Efrac, Jmax):
            hi = mid
        else:
            lo = mid
    return hi


def thmC_lower(p, k):
    """Theorem C: lower bound for #lines of PG(2,p) skew to k nondegenerate conics."""
    tot = p * p + p + 1
    for t in range(1, k + 1):
        tot -= math.comb(k, t) * ((2 * t - 1) * p ** 1.5 + (2 * t * t + 1) * p + 1)
    return tot / 2 ** k - k * (p + 1)


if __name__ == "__main__":
    print("# Theorem A: p1(k,D) = least p (real) from which skew > (sigma p/2)(p+1) is certified")
    for D in (2, 3, 4):
        for k in range(1, 6):
            v = p1([D] * k)
            print(f"D={D} k={k} sigma={sigma([D]*k):.4g} p1={v:.3e}")
    print("# Theorem B: J0(k), theta_k = 3/(13 J0), and the explicit admissible D at p = 1e12, 1e30, 1e100")
    for k in range(1, 7):
        J0 = 1
        while not (k ** (J0 + 1) / math.factorial(J0 + 1) <= 3 ** (-k) / 4):
            J0 += 2
        out = []
        for lp in (12, 30, 100):
            p = 10.0 ** lp
            d1 = 0.5 * (p ** 0.5 / (12 * (3 * math.e) ** k)) ** (1 / (2 * J0))
            d2 = 0.5 * (p / (72 * (3 * math.e) ** k)) ** (3 / (13 * J0))
            out.append(f"p=1e{lp}:D<={min(d1, d2):.3g}")
        print(f"k={k} J0={J0} theta={3/(13*J0):.4f} " + " ".join(out))
    print("# Theorem C (conics): Emax(p,k) = floor(2*LB/(p+1)) certified exceptional-set size")
    for k in range(1, 9):
        row = []
        for p in (101, 151, 199, 251, 307, 353, 401, 449, 503, 1009, 10007):
            lb = thmC_lower(p, k)
            row.append(f"{p}:{max(-1, math.floor(2 * lb / (p + 1)))}")
        print(f"k={k} " + " ".join(row))
    print("# Theorem C threshold: least p with LB>0 (k conics)")
    for k in range(1, 16):
        p = 3
        while thmC_lower(p, k) <= 0:
            p += 1 if p < 1000 else max(1, p // 1000)
        print(f"k={k} p0={p}  log2(p0)={math.log2(p):.2f}")
