"""Lemma N-infinity check at j = 3t = 6 (t = 2): three full conics C_k = {(a, k a^2)}, exponents m_c constant on
each curve. Predicted: |T| ~ (#lines with all three conics split) iff m_1+m_2+m_3 = 0 mod e, else O(sqrt p)-size."""
import numpy as np
from torus_model import dlog_table
p, e = 1009, 6
g, dl = dlog_table(p)
sq = {}
for x in range(1, p): sq.setdefault(x * x % p, x)
issq = np.zeros(p, bool); root = np.zeros(p, np.int64)
for v, x in sq.items(): issq[v] = True; root[v] = x
root[0] = 0
al, be = np.meshgrid(np.arange(1, p), np.arange(1, p), indexing='ij'); al = al.ravel(); be = be.ravel()
inv = lambda x: pow(int(x), p - 2, p)
ks = [1, 5, 11]
allsplit = np.ones(len(al), bool); prodcls = []
for k in ks:
    D = (al * al + 4 * k * be) % p
    sp = issq[D] & (D != 0)
    allsplit &= sp
    # product of the two roots = -beta/k ; class = dlog mod e (both roots nonzero as beta != 0)
    prodcls.append((dl[(-be * inv(k)) % p]) % e)
N = allsplit.sum()
zeta = np.exp(2j * np.pi / e)
print(f"p={p} e={e} conics k={ks}: lines with all three split = {N} (model p^2/8 = {(p-1)**2/8:.0f})")
for m in [(1, 2, 3), (1, 1, 4), (2, 2, 2), (1, 2, 2), (1, 1, 1), (1, 5, 0), (2, 3, 4), (3, 3, 3)]:
    ph = sum(mi * pc for mi, pc in zip(m, prodcls)) % e
    T = (zeta ** ph[allsplit]).sum()
    print(f"  m={m} sum mod e={sum(m)%e}: |T|/N={abs(T)/N:.4f}  |T|/(p)={abs(T)/p:.2f}")
# individual-root (non-constant) exponents on a full curve: predicted non-degenerate
r1 = []; 
k = ks[0]; D = (al * al + 4 * k * be) % p; s = root[D]
i2k = inv(2 * k)
a1 = ((al + s) * i2k) % p; a2 = ((al - s) * i2k) % p
ok = allsplit & (a1 != 0) & (a2 != 0)
for (m1, m2) in [(1, 0), (1, 2), (2, 5)]:
    ph = (m1 * dl[a1] + m2 * dl[a2] + 3 * prodcls[1] + 2 * prodcls[2]) % e  # total exponent sum m1+m2+6+4
    T = (zeta ** ph[ok]).sum()
    print(f"  curve-1 roots exponents ({m1},{m2}) [non-constant], curves 2,3 exps 3,2: |T|/N={abs(T)/ok.sum():.4f}")
