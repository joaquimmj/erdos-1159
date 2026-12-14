"""Independent checks of the pointwise inequalities, moment algebra and the 'moment barrier' of the external notes
(research/alteration, bf806bc): upper_repair.md, mixed_packing.md, mesoscopic.md, local_tail.md, strata.md.
Support set: pairs (R,B) of nonnegative integers with N = R+B >= 2 and R = B (mod 3).
Usage: python3 -B ineq_checks.py > ../out/ineq_checks.txt"""
import itertools, math
from fractions import Fraction as Fr
import sympy as sp
import numpy as np
from scipy.optimize import linprog

NMAX = 400
supp = [(R, N - R) for N in range(2, NMAX + 1) for R in range(N + 1) if (2 * R - N) % 3 == 0]
ind = lambda R, B: 1 if (R, B) == (1, 1) else 0

def check(name, f, mult):
    """f(R,B) <= mult * 1_{(1,1)} on the support; report equality cases."""
    bad = [(R, B) for (R, B) in supp if f(R, B) > mult * ind(R, B)]
    eq = [(R, B) for (R, B) in supp if f(R, B) == mult * ind(R, B)]
    print(f"  {name}: violations {bad[:5]} (count {len(bad)}), equality at {eq[:8]}, sup over support of f = {max(f(R,B) for R,B in supp)}")

print("1. pointwise inequalities (N <= %d)" % NMAX)
check("mixed_packing (1)  198-63R-18B-(4B-R)^2 <= 108*I", lambda R, B: 198 - 63 * R - 18 * B - (4 * B - R) ** 2, 108)
check("mixed_packing      36-9N-(R-B)^2 <= 18*I", lambda R, B: 36 - 9 * (R + B) - (R - B) ** 2, 18)
check("mesoscopic a       654-206R-71B-(7B-2R)^2 <= 352*I", lambda R, B: 654 - 206 * R - 71 * B - (7 * B - 2 * R) ** 2, 352)
check("mesoscopic b       510-134R+29B-3(7B-2R)^2 <= 330*I", lambda R, B: 510 - 134 * R + 29 * B - 3 * (7 * B - 2 * R) ** 2, 330)
check("upper_repair sec.2 N - binom(N,2) - RB <= 0", lambda R, B: (R + B) - (R + B) * (R + B - 1) // 2 - R * B, 0)

print("2. local_tail sec.1 (exact arithmetic in Q(sqrt 33))")
s33 = sp.sqrt(33)
bs = (9 - s33) / 4; t = sp.simplify((3 * bs - 2) / (4 - 3 * bs))
for l in (sp.Integer(0), sp.Rational(18, 11)):
    A = 6 + 24 * t + 6 * t ** 2 - 6 * l; U = 2 + 8 * t - t ** 2 - 2 * l; V = -1 + 8 * t + 2 * t ** 2 - l
    d = 4 + 10 * t + 4 * t ** 2 - 3 * l
    worst = None; eqs = []
    for (R, B) in supp:
        if R + B > 60: continue
        val = sp.simplify(A - U * R - V * B - (B - t * R) ** 2 - d * ind(R, B))
        fv = float(val)
        if abs(fv) < 1e-12:
            assert sp.simplify(val) == 0; eqs.append((R, B))
        elif fv > 0:
            print("   VIOLATION", l, (R, B), fv)
        worst = fv if worst is None else max(worst, fv)
    # moment bound: E Q_l with E R = a = 3-b, E B = b, var = mean, cov 0
    b = sp.symbols('b'); a = 3 - b
    EQ = A - U * a - V * b - ((b - t * a) ** 2 + b + t ** 2 * a)
    claim = 6 * t ** 2 + 2 * (1 - t ** 2) * b - ((1 + t) * b - 3 * t) ** 2 - l * b
    print(f"   l={l}: d_l={float(d):.6f} equality at {eqs}, max(Q_l - d_l I)={worst:.3g}; E Q_l - claimed moment form = {sp.simplify(sp.expand(EQ - claim))}; "
          f"bound at b*: {float((claim/d).subs(b, bs)):.10f}; at b=3/4: {float((claim/d).subs(b, sp.Rational(3,4))):.6f}; at b=3/2: {float((claim/d).subs(b, sp.Rational(3,2))):.6f}")
print("   b* = %.10f, x* = b*/3 = %.10f, t = %.10f" % (float(bs), float(bs / 3), float(t)))

print("3. moment algebra (E R = a = 3-b, E B = b, Var R = a, Var B = b, Cov = 0)")
b = sp.symbols('b'); a = 3 - b
E = lambda cR, cB, c0: c0 + cR * a + cB * b                      # linear part
Esq = lambda cR, cB: (cR * a + cB * b) ** 2 + cR ** 2 * a + cB ** 2 * b   # E (cR R + cB B)^2
m1 = sp.expand(198 - 63 * a - 18 * b - Esq(-1, 4)); print("   mixed_packing (1): E rhs =", sp.factor(m1), " claimed 6+30b-(5b-3)^2:", sp.expand(m1 - (6 + 30 * b - (5 * b - 3) ** 2)) == 0,
      "; at b=3/4 /108 =", sp.Rational(1, 108) * m1.subs(b, sp.Rational(3, 4)), "(claimed 149/576)")
m2 = sp.expand(36 - 9 * 3 - Esq(1, -1)); print("   mixed_packing second: E rhs =", m2, " = 6-(a-b)^2:", sp.expand(m2 - (6 - (a - b) ** 2)) == 0)
f = 24 + 90 * b - (9 * b - 6) ** 2
m3 = sp.expand(654 - 206 * a - 71 * b - Esq(-2, 7)); m4 = sp.expand(510 - 134 * a + 29 * b - 3 * Esq(-2, 7))
print("   mesoscopic: E a = f:", sp.expand(m3 - f) == 0, "; E b = 3f-242b:", sp.expand(m4 - (3 * f - 242 * b)) == 0)
b0 = max(sp.solve(243 * b ** 2 - 242 * b + 36, b)); print("   b0 = %.8f, b0/3 = %.8f; f(b0)/352 = %.8f; (3f-242b)(b0)/330 = %.8f" % (
    float(b0), float(b0 / 3), float(f.subs(b, b0) / 352), float((3 * f - 242 * b).subs(b, b0) / 330)))
# upper_repair (1): K
aa, bb = sp.symbols('a b', positive=True)
K = 1 + (1 - aa) ** 2 / aa + (1 - bb) ** 2 / bb
print("   upper_repair: K - 3/(ab) at a+b=3:", sp.simplify((K - 3 / (aa * bb)).subs(aa, 3 - bb)))
lam = sp.symbols('lam'); print("   upper_repair (3): roots of 3 lam^2 + 10 lam - 1:", [float(r) for r in sp.solve(3 * lam ** 2 + 10 * lam - 1, lam)], " 2-lam0 = %.5f" % (2 - (2 * math.sqrt(7) - 5) / 3))

print("4. the 'moment barrier' of mixed_packing sec.2 (balanced case), as a linear program")
def lp(nmax, sense, extra=None, a=1.5, b=1.5):
    S = [(R, N - R) for N in range(2, nmax + 1) for R in range(N + 1) if (2 * R - N) % 3 == 0]
    c = np.array([1.0 if x == (1, 1) else 0.0 for x in S])
    Aeq = [[1] * len(S), [R for R, B in S], [B for R, B in S], [R * R for R, B in S], [B * B for R, B in S], [R * B for R, B in S]]
    beq = [1, a, b, a * a + a, b * b + b, a * b]
    r = linprog(sense * c, A_eq=np.array(Aeq, float), b_eq=beq, bounds=(0, None), method='highs')
    return (sense * r.fun, [(S[i], round(float(x), 5)) for i, x in enumerate(r.x) if x > 1e-9]) if r.status == 0 else (None, r.message)
for nmax in (6, 8, 12, 20, 40, 80, 160):
    lo, slo = lp(nmax, 1); hi, shi = lp(nmax, -1)
    print(f"   N <= {nmax}: min P(1,1) = {lo:.6f}   (note's law with k={nmax//2}: {1/3 + 7/(12*(nmax//2-1)):.6f})   max P(1,1) = {hi:.6f}")
print("   minimiser at N<=40:", lp(40, 1)[1]); print("   maximiser at N<=40:", lp(40, -1)[1])
print("   unbalanced: (b, LP min, LP max, note lower max(.,.), local_tail x*, upper ab/3)")
for bv in (0.75, 0.8139, 0.9, 1.0, 1.2, 1.5):
    lo, _ = lp(120, 1, a=3 - bv, b=bv); hi, _ = lp(120, -1, a=3 - bv, b=bv)
    print("    b=%.4f  LP[min,max] = [%.5f, %.5f]   mixed_packing lower %.5f   ab/3 = %.5f" % (
        bv, lo, hi, max((6 + 30 * bv - (5 * bv - 3) ** 2) / 108, 1 / 3 - (3 - 2 * bv) ** 2 / 18), (3 - bv) * bv / 3))
# the two explicit laws of the note
def moments(law):
    tot = sum(law.values()); ER = sum(p * R for (R, B), p in law.items()); EB = sum(p * B for (R, B), p in law.items())
    return tot, ER, EB, sum(p * R * R for (R, B), p in law.items()) - ER ** 2, sum(p * B * B for (R, B), p in law.items()) - EB ** 2, sum(p * R * B for (R, B), p in law.items()) - ER * EB
print("   note's upper law:", moments({(1, 1): Fr(3, 4), (3, 3): Fr(1, 6), (6, 0): Fr(1, 24), (0, 6): Fr(1, 24)}))
for k in (4, 10, 1000):
    q = Fr(7, 12 * (k - 1) * (k - 2)); x = Fr(1, 3) + (k - 2) * q
    law = {(3, 0): Fr(1, 6), (0, 3): Fr(1, 6), (1, 1): x, (k, k): q, (2, 2): Fr(2, 3) - x - q}
    print(f"   note's lower law k={k}: masses>=0 {min(law.values()) >= 0}, (tot,ER,EB,VarR,VarB,Cov) = {moments(law)}, x = {float(x):.6f}")

print("5. strata.md table (alpha = 1, c = 0)")
def mu(d):
    cnt = [0] * (d + 1)
    for perm in itertools.permutations(range(d)):
        cnt[sum(1 for i, x in enumerate(perm) if i == x)] += 1
    return [Fr(c, math.factorial(d)) for c in cnt]
for d in (3, 4, 6):
    m = mu(d); lower = m[0] + max(21 * m[1] - 6 - 1, 0) / 42
    upper = (12 - sum(((j - 4) ** 2) * m[j] for j in range(3, d + 1))) / 16
    print(f"   d={d}: mu_0={m[0]}, mu_1={m[1]}, lower={lower}, upper={upper}")
