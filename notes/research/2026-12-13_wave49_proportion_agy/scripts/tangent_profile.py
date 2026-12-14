"""Tangent-line profile of stored witnesses: k_t = number of 1-lines through t in S.
Reports |S|/p, tau = #1-lines / p^2, mean k_t, and the fraction of points with k_t <= 6.
This controls the pruning reduction for Lemma M (memo section 5).
Usage: python3 tangent_profile.py > ../out/tangent_profile.txt"""
from pg import *

SW = os.path.join(REPO, 'notes/research/2026-12-11_sweep_p41_151/witnesses')
KC = os.path.join(REPO, 'notes/research/2026-12-12_wave24_kcensus/witnesses')
W16 = os.path.join(REPO, 'notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit')
L = [(11, os.path.join(REPO, 'results/q11_cap4.txt'), 4), (13, os.path.join(REPO, 'results/q13_cap5.txt'), 5)]
L += [(p, os.path.join(W16, 'PG2_%d_cap5_s%d_1.txt' % (p, s)), 5) for p, s in [(23, 61), (29, 78), (31, 77), (37, 77), (43, 101)]]
L += [(41, os.path.join(SW, 'p41_K5.txt'), 5)]
L += [(p, os.path.join(SW, 'p%d_K7.txt' % p), 7) for p in [59, 71, 73, 83, 89, 97, 101, 103, 107, 109, 113, 137, 139]]
L += [(p, os.path.join(KC, 'p%d_K8_kr_3.txt' % p), 8) for p in [151, 157, 167]]  # p >= 179 exceeds memory of the dense incidence matrix
print('p  C  |S|/p  tau=#1-lines/p^2  mean k_t  min k_t  frac(k_t<=6)  frac(k_t<=3)')
for p, path, C in L:
    S = read_set(path, p)
    inc = incidence(p)
    e = essential(S, p, inc)
    k = np.array(list(e.values()))
    tau = k.sum() / p ** 2
    print('%3d %d  %.2f   %.3f   %6.2f   %d   %.3f   %.3f' % (p, C, len(S) / p, tau, k.mean(), k.min(), np.mean(k <= 6), np.mean(k <= 3)))
