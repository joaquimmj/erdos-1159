"""Control in characteristic 3 (q = 9, 27, 243) and at primes: two-curve H_{1,t}-invariant sets
S = C_{k1} u C_{k2} u V (C_k = {(a, k a^t)}), generic-line load law versus the model nu of the memo
(e = 1: L = Fix(sigma_1) + Fix(sigma_2), sigma_i iid uniform in S_t)."""
import numpy as np, sys
from math import factorial
from itertools import permutations

IRR = {2: [2, 1, 1], 3: [1, 2, 0, 1], 5: [1, 2, 0, 0, 0, 1]}  # x^2+x+2, x^3+2x+1, x^5+2x+1 over F_3 (low->high)

def gf_tables(r):
    q = 3 ** r; poly = IRR[r]
    def mulx(v):  # v list of r coeffs, multiply by x mod poly
        top = v[-1]; w = [0] + v[:-1]
        return [(w[i] - top * poly[i]) % 3 for i in range(r)]
    def enc(v): return sum(c * 3 ** i for i, c in enumerate(v))
    exp = []; v = [1] + [0] * (r - 1)
    for k in range(q - 1):
        exp.append(enc(v)); v = mulx(v)
    exp = np.array(exp)
    assert len(set(exp.tolist())) == q - 1, "x not primitive"
    log = np.zeros(q, dtype=np.int64); log[exp] = np.arange(q - 1)
    add = np.zeros((q, q), dtype=np.int64)
    digits = np.array([[(a // 3 ** i) % 3 for i in range(r)] for a in range(q)])
    for a in range(q):
        add[a] = ((digits[a][None, :] + digits) % 3 * (3 ** np.arange(r))[None, :]).sum(1)
    neg = ((-digits) % 3 * (3 ** np.arange(r))).sum(1)
    return q, exp, log, add, neg

def gf_hist(r, t, k1, k2):
    q, exp, log, add, neg = gf_tables(r)
    n = q - 1
    def mul(a, b): return 0 if a == 0 or b == 0 else int(exp[(log[a] + log[b]) % n])
    pts = []
    for k in (k1, k2):
        for a in range(1, q):
            pts.append((a, mul(k, int(exp[(log[a] * t) % n]))))
    load = np.zeros((q, q), dtype=np.int64)
    for (x, y) in pts:
        for al in range(1, q):
            b = int(add[y, neg[mul(al, x)]])  # beta = y - alpha x
            load[al, b] += 1
    L = load[1:, 1:]
    return q, np.bincount(L.ravel())

def prime_hist(p, t, k1, k2):
    a = np.arange(1, p, dtype=np.int64); alph = np.arange(1, p, dtype=np.int64)
    load = np.zeros(p * p, dtype=np.int64)
    for k in (k1, k2):
        x = a; y = k * np.array([pow(int(v), t, p) for v in a]) % p
        for i in range(0, len(x), 300):
            beta = (y[i:i+300, None] - alph[None, :] * x[i:i+300, None]) % p
            load += np.bincount((alph[None, :] * p + beta).ravel(), minlength=p * p)
    return np.bincount(load.reshape(p, p)[1:, 1:].ravel())

def model_two_whole(t):
    from collections import Counter
    c = Counter(sum(1 for i, x in enumerate(pm) if i == x) for pm in permutations(range(t)))
    f = np.zeros(t + 1)
    for k, v in c.items(): f[k] = v / factorial(t)
    return np.convolve(f, f)

def fm(law, J=6):
    k = np.arange(len(law), dtype=float); out = []
    for j in range(1, J + 1):
        ff = np.ones_like(k)
        for i in range(j): ff *= (k - i)
        out.append(float((ff * law).sum()))
    return out

def show(tag, h, t):
    law = h / h.sum(); nu = model_two_whole(t)
    print(f"{tag}: hist={ {i: int(c) for i, c in enumerate(h) if c} }  P0={law[0]:.4f}  model nu(0)={nu[0]:.4f}  "
          f"M1..6={[round(x,3) for x in fm(law)]}  model={[round(x,3) for x in fm(nu)]}", flush=True)

if __name__ == '__main__':
    for r in (2, 3, 5):
        q, h = gf_hist(r, 3, 1, gf_tables(r)[3][1] if False else None) if False else (None, None)
    for r in (2, 3, 5):
        q, exp, log, add, neg = gf_tables(r)
        minus1 = int(neg[1])
        q, h = gf_hist(r, 3, 1, minus1); show(f"q={q} t=3 (char) S={{y=x^3}}u{{y=-x^3}}", h, 3)
        if r in (3, 5):
            q, h = gf_hist(r, 5, 1, minus1); show(f"q={q} t=5 S={{y=x^5}}u{{y=-x^5}}", h, 5)
    for p in (1009, 3001):
        h = prime_hist(p, 3, 1, p - 1); show(f"p={p} t=3 S={{y=x^3}}u{{y=-x^3}}", h, 3)
