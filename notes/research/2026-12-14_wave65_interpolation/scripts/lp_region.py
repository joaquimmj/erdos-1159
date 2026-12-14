"""Type-level (limit p -> infinity) consequences of Theorem A for (1..C)-sets.

A type is a probability vector tau on {1..C} (tau_i = t_i / p^2) with  sum i tau_i = alpha,  sum i(i-1) tau_i = alpha^2.
Theorem A (limit form), for every t >= 1:
     E_t^2 := sum_i (t-i)_+ (t-i+1) tau_i  >=  beta_t(alpha) := min(1, ((2t/(2t+1)) (t + 1/2 - alpha)_+)^2).
(a) feasible alpha-interval: moments only / moments + Theorem A for all t  (=> forbidden region in (C, alpha));
(b) where Theorem A cuts off moment-feasible types at all: min over types of E_t^2 compared with beta_t;
(c) finite exact scan (C = 4, 5, primes p <= 199): is any size s removed by the finite form
        e := isqrt(L_t) < p - max(C,t)  =>  2 t s + (2t+1) e >= (2t+1) t p + t ?
Usage: python3 -B lp_region.py > ../out/lp_region.txt"""
import numpy as np, math
from scipy.optimize import linprog

def beta(t, al):
    return min(1.0, ((2 * t / (2 * t + 1)) * max(0.0, t + 0.5 - al)) ** 2)

def Et_row(t, C):
    return np.array([max(0, t - i) * (max(0, t - i) + 1) for i in range(1, C + 1)], dtype=float)

def feasible(C, al, withA):
    y = np.arange(1, C + 1, dtype=float)
    Aeq = np.array([np.ones(C), y, y * (y - 1)]); beq = np.array([1, al, al * al])
    Aub, bub = [], []
    if withA:
        for t in range(1, C + 1):
            Aub.append(-Et_row(t, C)); bub.append(-beta(t, al))
    r = linprog(np.zeros(C), A_ub=np.array(Aub) if Aub else None, b_ub=np.array(bub) if bub else None,
                A_eq=Aeq, b_eq=beq, bounds=[(0, 1)] * C, method='highs')
    return r.status == 0

def minE(C, al, t):
    y = np.arange(1, C + 1, dtype=float)
    Aeq = np.array([np.ones(C), y, y * (y - 1)]); beq = np.array([1, al, al * al])
    r = linprog(Et_row(t, C), A_eq=Aeq, b_eq=beq, bounds=[(0, 1)] * C, method='highs')
    return r.fun if r.status == 0 else None

def ok_type(p, s, C, tv):
    """finite Theorem A for all folds t on the type vector tv = [t_1..t_C]"""
    for t in range(1, C + 1):
        L = sum(max(0, t - i) * (max(0, t - i) + 1) * tv[i - 1] for i in range(1, C + 1))
        e = math.isqrt(L)
        if e < p - max(C, t) and 2 * t * s + (2 * t + 1) * e < (2 * t + 1) * t * p + t:
            return False
    return True

def intervals(vals, flags):
    out, start = [], None
    for a, f in zip(vals, flags):
        if f and start is None: start = a
        if not f and start is not None: out.append((start, prev)); start = None
        prev = a
    if start is not None: out.append((start, prev))
    return out

if __name__ == '__main__':
    grid = [round(1 + 0.005 * i, 3) for i in range(0, 2600)]
    print("(a) feasible alpha (grid step 0.005).  moment window = [(C - sqrt(C^2-4C))/2, (C + sqrt(C^2-4C))/2]")
    for C in range(4, 15):
        lo, hi = (C - math.sqrt(C * C - 4 * C)) / 2, (C + math.sqrt(C * C - 4 * C)) / 2
        g = [a for a in grid if a <= C]
        m = intervals(g, [feasible(C, a, False) for a in g])
        w = intervals(g, [feasible(C, a, True) for a in g])
        print(f"  C={C:2d}: window [{lo:.4f}, {hi:.4f}]  moments feasible {m}   moments + Theorem A (all t) feasible {w}")
    print("(b) alpha-ranges where Theorem A (fold t) cuts off some moment-feasible type: min_type E_t^2 < beta_t")
    for C in range(4, 15):
        lo, hi = (C - math.sqrt(C * C - 4 * C)) / 2, (C + math.sqrt(C * C - 4 * C)) / 2
        for t in range(2, C + 1):
            g = [a for a in grid if max(lo, 1.5) <= a <= hi]
            fl, depth = [], 0.0
            for a in g:
                mE = minE(C, a, t)
                cut = mE is not None and mE < beta(t, a) - 1e-9
                fl.append(cut)
                if cut: depth = max(depth, beta(t, a) - mE)
            iv = intervals(g, fl)
            if iv:
                print(f"  C={C:2d} t={t}: cut for alpha in {iv}, max of beta_t - min E_t^2 = {depth:.4f}")
    print("(c) finite exact scan: sizes s removed by Theorem A' (finite form, all folds t) for ALL integer types")
    def primes(n): return [p for p in range(5, n) if all(p % d for d in range(2, int(p ** .5) + 1))]
    def types4(p, s):
        N = p * p + p + 1
        for t3 in range(0, N + 1):
            a1, a2, a3 = N - t3, s * (p + 1) - 3 * t3, s * (s - 1) - 6 * t3
            num = a3 - 2 * (a2 - a1)                       # = 6 t4
            if num < 0: break
            if num % 6: continue
            t4 = num // 6; t2 = a2 - a1 - 3 * t4; t1 = a1 - t2 - t4
            if min(t1, t2, t4) >= 0: yield [t1, t2, t3, t4]
    def types5(p, s):
        """types of a cap-5 set, heavy types (many 5-secants, hence many tangents) first"""
        N = p * p + p + 1
        for t5 in range(s * (s - 1) // 20, -1, -1):
            for t4 in range(0, (s * (s - 1) - 20 * t5) // 12 + 1):
                a1, a2, a3 = N - t4 - t5, s * (p + 1) - 4 * t4 - 5 * t5, s * (s - 1) - 12 * t4 - 20 * t5
                num = a3 - 2 * (a2 - a1)                   # = 2 t3
                if num < 0: break
                if num % 2: continue
                t3 = num // 2; t2 = a2 - a1 - 2 * t3; t1 = a1 - t2 - t3
                if min(t1, t2, t3) >= 0: yield [t1, t2, t3, t4, t5]
    for C, gen, pmax in ((4, types4, 200), (5, types5, 48)):
        sizes_total, removed, blok, detail = 0, 0, 0, []
        for p in primes(pmax):
            for s in range(p + 2, C * p + 1):
                found, survives = False, False
                for tv in gen(p, s):
                    found = True
                    if ok_type(p, s, C, tv): survives = True; break
                if found:
                    sizes_total += 1
                    if not survives:
                        removed += 1
                        if 2 * s < 3 * p + 1: blok += 1
                        else: detail.append((p, s))
        print(f"  C={C}, primes 5 <= p < {pmax}: moment-feasible sizes {sizes_total}, removed {removed}, of which in the t = 1 range "
              f"s < (3p+1)/2: {blok}; removed with s >= (3p+1)/2: {detail}")
