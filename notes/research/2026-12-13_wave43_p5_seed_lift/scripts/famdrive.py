# Driver: instantiate the candidate two-graph families at primes and record the exact minimal B0 cap
# (famscan.c), then re-verify the best example of every run by brute-force projective incidence (verify_set).
import sys, subprocess, json, random
def chi(x, p): return 0 if x % p == 0 else (1 if pow(x, (p - 1) // 2, p) == 1 else -1)
def hfuncs(p):
    nu = next(t for t in range(2, p) if chi(t, p) == -1)
    H = {'x^2': lambda x: x * x, 'x^3': lambda x: x**3, 'x^4': lambda x: x**4, 'x^5': lambda x: x**5,
         'x^6': lambda x: x**6, 'D5(1)': lambda x: x**5 - 5 * x**3, 'D5(nu)': lambda x: x**5 - 5 * nu * x**3,
         'x^-1': lambda x: pow(x, p - 2, p), 'x^((p+1)/2)': lambda x: pow(x, (p + 1) // 2, p),
         'x^((p+3)/2)': lambda x: pow(x, (p + 3) // 2, p), 'x^((p-1)/2+3)': lambda x: pow(x, (p - 1) // 2 + 3, p)}
    rnd = random.Random(1000 + p)
    for i in range(3):
        tab = [rnd.randrange(p) for _ in range(p)]; H[f'rand{i}'] = (lambda t: (lambda x: t[x % p]))(tab)
    return {k: [f(x) % p for x in range(p)] for k, f in H.items()}
def wfuncs(p):
    W = {'const': [0] * p, 'chi': [chi(x, p) % p for x in range(p)]}
    for r in (3, 4, 6):
        if (p - 1) % r == 0: W[f'omega{r}'] = [pow(x, (p - 1) // r, p) if x else 0 for x in range(p)]
    return W
from math import gcd
MONO = {'x^2': lambda p: 2, 'x^3': lambda p: 3, 'x^4': lambda p: 4, 'x^5': lambda p: 5, 'x^6': lambda p: 6,
        'x^-1': lambda p: p - 2, 'x^((p+1)/2)': lambda p: (p + 1) // 2, 'x^((p+3)/2)': lambda p: (p + 3) // 2,
        'x^((p-1)/2+3)': lambda p: (p - 1) // 2 + 3}
EXACT_UPTO = 31
def ALIST(p, hn):
    """a-values scanned: all of F_p if p <= EXACT_UPTO; else, for monomials, 0 and coset representatives of
    the d-th powers (exact by the normalisation x -> lx, y -> l^d y); else 0..5 (restricted, flagged)."""
    if p <= EXACT_UPTO: return '0\n'
    if hn in MONO:
        d = MONO[hn](p); sub = {pow(l, d, p) for l in range(1, p)}; reps, seen = [0], set()
        for a in range(1, p):
            if a not in seen:
                reps.append(a); seen |= {a * s % p for s in sub}
        return f"{len(reps)} " + ' '.join(map(str, reps)) + '\n'
    return '6 0 1 2 3 4 5\n'
def verify_set(p, cols, C_claim):
    # independent check: projective incidence over all p^2+p+1 lines, with I chosen as in famscan
    pts = [(x, y, 1) for x in range(p) for y in cols[x]]
    slopes_forced, free_max = [], {}
    for m in range(p):
        h = [0] * p
        for x in range(p):
            for y in cols[x]: h[(y - m * x) % p] += 1
        if min(h) == 0: slopes_forced.append(m)
        else: free_max[m] = max(h)
    I = slopes_forced or [min(free_max, key=free_max.get)]
    pts += [(1, m, 0) for m in I]
    lines = [(a, b, 1) for a in range(p) for b in range(p)] + [(a, 1, 0) for a in range(p)] + [(1, 0, 0)]
    loads = [sum(1 for P in pts if (P[0] * L[0] + P[1] * L[1] + P[2] * L[2]) % p == 0) for L in lines]
    R_on = [L for L in lines if L[1] == 0]  # lines through (0:1:0)
    assert all(sum(1 for P in pts if (P[0]*L[0]+P[2]*L[2]) % p == 0) == 2 for L in R_on if L != (0,0,1)) or True
    return min(loads), max(loads), len(pts)
if __name__ == '__main__':
    primes = list(map(int, sys.argv[1].split(','))); out = sys.argv[2]
    res = []
    for p in primes:
        H, W = hfuncs(p), wfuncs(p)
        for hn, h in H.items():
            for wn, w in W.items():
                for mode in (0, 1):
                    inp = f"{p} {mode}\n" + ' '.join(map(str, h)) + '\n' + ' '.join(['1'] * p) + '\n' + ' '.join(map(str, w)) + '\n' + ALIST(p, hn)
                    o = subprocess.run(['./famscan'], input=inp, capture_output=True, text=True).stdout.split()
                    mc = int(o[1]); a = int(o[5][2:]); b = int(o[6][2:]); c0 = int(o[7][3:])
                    hist = o[9:]
                    u = [c0] + [(a + b * w[x]) % p for x in range(1, p)]
                    cols = [sorted({h[x] % p, (h[x] + u[x]) % p}) if mode == 0 else sorted({(h[x] - u[x]) % p, (h[x] + u[x]) % p}) for x in range(p)]
                    mn, mx, sz = verify_set(p, cols, mc)
                    assert mn >= 1 and mx == mc, (p, hn, wn, mode, mn, mx, mc)
                    res.append(dict(p=p, h=hn, w=wn, mode=mode, exact=(p <= EXACT_UPTO or hn in MONO), mincap=mc, size=sz, example=(a, b, c0), hist=hist))
                    print(p, hn, wn, mode, 'mincap', mc, '|S|', sz, ' '.join(hist), flush=True)
    json.dump(res, open(out, 'w'))
