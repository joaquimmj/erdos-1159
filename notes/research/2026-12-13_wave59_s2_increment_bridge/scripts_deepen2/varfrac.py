"""Check of the variance-fraction identity (deepen2.md, Lemma F1), Singer model, p prime:
   sum_lines (P_H L - mean L)^2 / sum_lines (L - mean L)^2 = (E_H(S) - |S|/N) / (1 - |S|/N)
and of the high-fill lemma (Lemma F2): if E_H(S) >= eta then the orbits of H filled to >= eta/2 carry >= eta|S|/2
points of S.  Uses the Singer helpers of ../scripts/pgp.py (read only).  Run from this directory."""
import sys, numpy as np
sys.path.insert(0, '../scripts')
from pgp import singer, singer_D, divisors
rng = np.random.default_rng(11)
for p in (7, 11, 13):
    N = p * p + p + 1
    idx, pos, M = singer(p); D = singer_D(p, idx)
    worst = 0.0; worst2 = 1e9
    for trial in range(6):
        s = np.zeros(N)
        S = rng.choice(N, size=int((1.5 + trial) * p), replace=False); s[S] = 1
        L = np.array([s[(D + a) % N].sum() for a in range(N)])
        for dd in divisors(N):
            if dd in (1, N): continue
            H = np.arange(0, N, dd)
            PL = np.mean([np.roll(L, h) for h in H], axis=0)
            PS = np.mean([np.roll(s, h) for h in H], axis=0)
            E = np.dot(PS, s) / s.sum()
            lhs = np.sum((PL - L.mean()) ** 2) / np.sum((L - L.mean()) ** 2)
            rhs = (E - s.sum() / N) / (1 - s.sum() / N)
            worst = max(worst, abs(lhs - rhs))
            # F2: points of S on orbits (cosets of H) with fill >= E/2
            hi = (PS >= E / 2) & (s > 0)
            worst2 = min(worst2, hi.sum() / (E * s.sum() / 2))
    print(f"p={p} N={N}: max |variance fraction - (E-|S|/N)/(1-|S|/N)| = {worst:.2e};"
          f"  min ratio (#S on high-fill orbits)/(E|S|/2) = {worst2:.3f} (must be >= 1)")
