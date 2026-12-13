"""Prop 3.1: for a (1..C)-set S of PG(2,q), q = p^h, C <= p, and any residue j, the codeword
A 1_S - j*1 (mod p) has weight #{L : x_L != j} >= min_j [sum_L (x_L - j)^2] / max((j-1)^2, (C-j)^2),
with sum_L (x_L - j)^2 = s(s-1) + s(q+1) - 2 j s (q+1) + j^2 N (moments). Compare with the
Szonyi-Weiner thresholds (sqrt(q)/2)(q+1) (Thm 4.2, q > 17) and, for prime q, Thm 4.8's range."""
import math
print('p   C  s>=3(p+1)/2   min weight bound   /N     SW 4.2 threshold   ratio')
for p in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 47, 53, 59, 61, 101, 307, 1009):
    for C in (4, 5, 6, 8):
        if C > p: continue
        q = p; N = q * q + q + 1; best = None
        lo = max(1, (q * q + q + 1) // (C * q - C + 1))  # crude lower end
        for s in range(-(-3 * (q + 1) // 2), C * q + 2):   # Blokhuis: s >= 3(p+1)/2 (no line in S)
            m2 = s * (s - 1) + s * (q + 1); m1 = s * (q + 1)
            w = min((m2 - 2 * j * m1 + j * j * N) / max((j - 1) ** 2, (C - j) ** 2, 1) for j in range(1, C + 1))
            if w > 0 and (best is None or w < best[0]):
                best = (w, s)
        th = math.sqrt(q) / 2 * (q + 1)
        print(f'{p:<4}{C:<3}         {best[0]:>12.0f} (s={best[1]})  {best[0]/N:.3f}  {th:>10.0f}   {best[0]/th:.1f}')
