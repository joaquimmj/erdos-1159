"""Random-like profiles pass Theorem A.  For loads distributed as Poisson(alpha) (the profile of a random set of alpha*p
points, and to first order of the stored witnesses with cap ~ log p), compute for every fold t >= 2
    E_t^2 = E[(t-y)_+ (t-y+1)]   and   beta_t(alpha) = min(1, ((2t/(2t+1)) (t + 1/2 - alpha)_+)^2).
Theorem A (limit form) requires E_t^2 >= beta_t.  Output: the least margin over alpha in [1.5, 15], and the alphas where
the statement is applicable at all (E_t^2 < 1 and alpha < t + 1/2).
Usage: python3 -B poisson_check.py > ../out/poisson_check.txt"""
import math

def Et2(al, t):
    return sum(math.exp(-al) * al ** y / math.factorial(y) * (t - y) * (t - y + 1) for y in range(0, t))

worst = (9, None)
appl = []
for i in range(150, 1501):
    al = i / 100
    for t in range(2, 20):
        b = min(1.0, ((2 * t / (2 * t + 1)) * max(0.0, t + 0.5 - al)) ** 2)
        E = Et2(al, t)
        if E - b < worst[0]: worst = (E - b, (al, t, E, b))
        if E < 1 and al < t + 0.5: appl.append((al, t, round(E, 3), round(b, 4)))
print("least margin E_t^2 - beta_t over alpha in [1.5, 15], t in 2..19:", worst)
print("applicable (E_t^2 < 1, alpha < t + 1/2) cases:", len(appl), "; range of alpha:",
      (min(a for a, *_ in appl), max(a for a, *_ in appl)) if appl else None, "; folds:", sorted(set(t for _, t, *_ in appl)))
print("examples:", appl[:3], appl[-3:])
