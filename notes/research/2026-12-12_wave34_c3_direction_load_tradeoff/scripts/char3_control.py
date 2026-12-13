"""Controls in characteristic 3 (and 5, 7): cap and bijective slopes of power maps over F_q.
Also checks Lemma 2 (Redei moment lemma) in the form: for each determined slope m,
#{b : L_m(b) = 1 mod char} <= q - 1 - k, k = #bijective non-vertical slopes."""
import sys
from gf import GF
def stats(F, f):
    q = F.q; A, M = F.add, F.mul
    caps, bij, n1 = 0, [], {}
    loads = {}
    for m in range(q):
        L = [0]*q
        for x in range(q):
            L[A[f[x]][F.neg[M[m][x]]]] += 1
        loads[m] = L
        caps = max(caps, max(L))
        if max(L) == 1: bij.append(m)
    k = len(bij)
    worst = max((sum(1 for b in range(q) if L[b] % F.p == 1) for m, L in loads.items() if m not in bij), default=None)
    return caps, k, worst
def power(F, e):
    out = []
    for x in range(F.q):
        r = 1 if e == 0 else x if e == 1 else None
        y = 1
        for _ in range(e): y = F.mul[y][x]
        out.append(y)
    return out
for q, e in [(9, 3), (27, 3), (81, 3), (243, 3), (81, 9), (243, 9), (25, 5), (49, 7), (25, 3), (49, 3), (27, 9)]:
    F = GF(q); f = power(F, e)
    cap, k, w = stats(F, f)
    print(f"q={q} f=x^{e}: cap={cap} #bij(non-vertical)={k}  max_m #(L=1 mod char) over determined m = {w}  (Lemma-2 bound q-1-k = {q-1-k})")
