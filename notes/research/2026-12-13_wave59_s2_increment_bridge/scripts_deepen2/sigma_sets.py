"""Frobenius two-graph sets at q = 3^r (deepen2.md, Section 5.2).
S_sigma(g) = {(x, x^sigma), (x, g x^sigma) : x != 0} u {(1:0:0), (0:1:0)} [optionally (0,0)], sigma = 3^k.
S_sigma is invariant under H_{1,sigma} = {diag(l, l^sigma, 1)} (width t = sigma, index e = 1).
For each q, k and each g != 0, 1 report the load histogram over all q^2+q+1 lines.
Run from this directory: python3 sigma_sets.py > ../out_deepen2/sigma_sets.txt"""
import numpy as np, math
from ff import field

def run(q, ks):
    p, ADD, MUL = field(q)
    # powers
    POW = lambda x, e: _pow(MUL, x, e)
    xs = np.arange(1, q)
    print(f"# q = {q}")
    for k in ks:
        sig = 3 ** k
        if math.gcd(k, round(math.log(q, 3))) != 1:
            continue
        xsig = np.array([_pow(MUL, int(x), sig) for x in xs])
        found = []
        for g in range(2, q):
            # line y = a x + b, all a, b; count x != 0 with x^sig = a x + b, and g x^sig = a x + b
            y1 = xsig; y2 = MUL[g][xsig]
            hist = {}
            # loads of y = a x + b: affine points on curve 1 and 2 (x != 0), plus (1:0:0) iff a = 0
            for a in range(q):
                ax = MUL[a][xs]
                # b = y - a x  -> use additive inverse table
                NEG = _neg(ADD, q)
                b1 = ADD[y1, NEG[ax]]; b2 = ADD[y2, NEG[ax]]
                cnt = np.bincount(b1, minlength=q) + np.bincount(b2, minlength=q)
                cnt = cnt + (1 if a == 0 else 0)
                for v in cnt: hist[int(v)] = hist.get(int(v), 0) + 1
            # vertical lines x = c: c != 0 -> 2 curve points + (0:1:0); c = 0 -> (0:1:0) only (+ (0,0) if added)
            hist[3] = hist.get(3, 0) + (q - 1); hist[1] = hist.get(1, 0) + 1
            # line at infinity: both vertices
            hist[2] = hist.get(2, 0) + 1
            ok = min(hist) >= 1 and max(hist) <= 4
            found.append((g, ok, dict(sorted(hist.items()))))
        nok = sum(1 for f in found if f[1])
        ex = next((f for f in found if f[1]), found[0])
        print(f"  sigma = 3^{k} = {sig:4d}: g with S a (1..4)-set: {nok}/{len(found)};  example g={ex[0]} hist={ex[2]} |S|={2*(q-1)+2}")

_negc = {}
def _neg(ADD, q):
    if q not in _negc:
        _negc[q] = np.array([int(np.where(ADD[a] == 0)[0][0]) for a in range(q)])
    return _negc[q]

def _pow(MUL, x, e):
    r = 1
    while e:
        if e & 1: r = int(MUL[r, x])
        x = int(MUL[x, x]); e >>= 1
    return r

if __name__ == '__main__':
    run(27, [1, 2])
    run(243, [1, 2, 3, 4])
