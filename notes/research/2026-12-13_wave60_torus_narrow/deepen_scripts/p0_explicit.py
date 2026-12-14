"""Explicit thresholds for Theorems G and G' (deepen.md Section 2).
(G):  exp(-kappa_t C') > 5 p^{-1/2} sum_{i=1}^J (i+4) t^i e^{i-1} C'^i / i!,  C' = C(p-1)/(p-2), J = 2 ceil(C/2),
      together with p >= (2J+3)^2, p > t, C < (p-1)/(e t).
(1) least real p (as log10) satisfying all conditions, by bisection in log p (the condition is monotone in p);
(2) the closed-form sufficient threshold
      P0(C,t,e) = max{1002, (2J+3)^2, etC+2, 25 (J+4)^2 J^2 exp(2.002 kappa_t C) (1.001 t e C)^{2J} / e^2};
(3) Theorem G': least L0 such that  0.330 L/log(2L) + log 5 + log((L/5+5)(L/5+1)) < L/10  for all L >= L0
      (checked on a grid up to 1e7 and by the sign of the derivative beyond L0)."""
from math import log, exp, ceil, factorial
k3 = 1.5 * log(3)
def kap(t):
    dt = sum((-1)**k / factorial(k) for k in range(t + 1)); return log(1 / dt) / (1 - dt)
def holds(lp, C, t, e):   # lp = natural log of p
    J = 2 * ceil(C / 2)
    if lp < 2 * log(2 * J + 3) or lp <= log(t) or log(C * e * t + 1) >= lp: return False
    Cp = C * (1 + 1 / (exp(lp) - 2)) if lp < 690 else C
    lS = log(sum((i + 4) * t**i * e**(i - 1) * Cp**i / factorial(i) for i in range(1, J + 1)))
    return -kap(t) * Cp > log(5) - lp / 2 + lS
def least(C, t, e):
    lo, hi = 1.0, 5000.0
    assert holds(hi, C, t, e)
    for _ in range(200):
        mid = (lo + hi) / 2
        if holds(mid, C, t, e): hi = mid
        else: lo = mid
    for lp in [hi + k * 0.5 for k in range(1, 400)]: assert holds(lp, C, t, e)   # monotone beyond
    return hi / log(10)
def closed(C, t, e):
    J = 2 * ceil(C / 2)
    a = log(25) + 2 * log((J + 4) * J) + 2.002 * kap(t) * C + 2 * J * log(1.001 * t * e * C) - 2 * log(e)
    return max(log(1002), 2 * log(2 * J + 3), log(e * t * C + 2), a) / log(10)
print("log10 of the least p satisfying (G) [closed-form P0 in brackets]; e = 1, 10: bounded index = AGY's class")
print(" t  C  J | e=1 (AGY)      e=10 (AGY)     e=100          e=1000         e=10^4")
for t in (2, 3, 5):
    for C in range(4, 9):
        J = 2 * ceil(C / 2)
        row = "  ".join(f"{least(C,t,e):5.1f} [{closed(C,t,e):5.1f}]" for e in (1, 10, 100, 1000, 10000))
        print(f" {t}  {C}  {J} | {row}")
# G'
def g(L): return L / 10 - (0.330 * L / log(2 * L) + log(5) + log((L / 5 + 5) * (L / 5 + 1)))
L = 10.0
while g(L) <= 0: L += 0.01
L0 = L
assert all(g(L0 + k * 0.37) > 0 for k in range(0, 30000))
assert all(g(10**(k / 100)) > 0 for k in range(int(100 * log(L0, 10)) + 1, 701))
# derivative check: g'(L) = 0.1 - 0.33 (log(2L)-1)/log(2L)^2 - 1/(L+25) - 1/(L+5) > 0 for L >= L0
assert all(0.1 - 0.33 * (log(2 * x) - 1) / log(2 * x)**2 - 1 / (x + 25) - 1 / (x + 5) > 0 for x in [L0 + k for k in range(100000)])
print(f"\nTheorem G': inequality holds for all L >= L0 = {L0:.2f}, i.e. p >= exp({L0:.2f}) = 10^{L0/log(10):.1f}")
print("   (derivative positive on [L0, L0+1e5]; for larger L, 0.33(log 2L - 1)/log^2 2L < 0.05 and 2/(L+5) < 0.05)")
# numerical content of G (not G'): for p = 10^k, max C excluded
print("\nLargest C such that (G) excludes every invariant (1..C')-set, C' <= C (direct from (G)):")
for t in (2, 3):
    for lp10 in (20, 50, 100, 200):
        out = []
        for e in (1, 10, 1000, 10**6):
            best = 0
            for C in range(1, 300):
                if holds(lp10 * log(10), C, t, e): best = C
                else: break
            out.append(f"e={e:g}: C<={best}")
        print(f"  t={t} p=10^{lp10}: " + ", ".join(out))
