"""Check that S_t = {(x, x^t)} u {(x, -x^t)} u {(0:1:0)} is a (1..4)-set of PG(2, 3^(2j+1)) for t = 3^j,
by counting every line (nonvertical y = lam x + mu, vertical, line at infinity). Usage: twograph_t.py r t"""
import sys
from collections import Counter
from ff import Field
r, t = int(sys.argv[1]), int(sys.argv[2])
F = Field(3, r); q = F.q
pw = [F.pw(x, t) for x in range(q)]
lo, hi = 99, 0
for lam in range(q):
    c1 = Counter(F.sub(pw[x], F.mul(lam, x)) for x in range(q))          # x^t - lam x = mu
    c2 = Counter(F.sub(F.neg[pw[x]], F.mul(lam, x)) for x in range(q))   # -x^t - lam x = mu
    for mu in range(q):
        k = c1[mu] + c2[mu] - (1 if mu == 0 else 0)  # (0,0) lies on both graphs
        lo, hi = min(lo, k), max(hi, k)
# vertical lines x = c: (c, c^t), (c, -c^t), infinity -> 3 (c != 0) or 2 (c = 0); line at infinity: 1
lo, hi = min(lo, 1, 2), max(hi, 3)
print(f"q={q} t={t}: |S|={2*q}, line loads in [{lo},{hi}]")
