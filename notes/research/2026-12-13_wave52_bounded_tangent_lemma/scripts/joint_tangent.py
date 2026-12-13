"""Monodromy check for Prop F_K (K > 3): for a witness T, random g in PGL(3,p) and a random smooth cubic E,
estimate P(all k_t tangent lines of gt meet E(F_p)) and P(... and >= 1 of them is an E-unisecant),
against the independence prediction (2/3)^k and (2/3)^k - (1/6)^k... (all lines meet but none in exactly one:
(1/6)^k under independence: 1-point lines have density 1/2, 2- or 3-point lines 1/6).
Usage: python3 joint_tangent.py > ../out/joint_tangent.txt"""
import random
import sys

from pgs import *

rng = random.Random(9191)


def ginv(g, p):
    M = [[int(g[i][j]) % p for j in range(3)] + [int(i == j) for j in range(3)] for i in range(3)]
    for c in range(3):
        r = next(i for i in range(c, 3) if M[i][c])
        M[c], M[r] = M[r], M[c]
        iv = pow(M[c][c], p - 2, p)
        M[c] = [(x * iv) % p for x in M[c]]
        for i in range(3):
            if i != c and M[i][c]:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[c])]
    return np.array([r[3:] for r in M], dtype=np.int64)


print('# p file  k  trials  P(all meet)  (2/3)^k  P(all meet & >=1 unisecant)  (2/3)^k-(1/6)^k')
for p, f in [(137, 'notes/research/2026-12-11_sweep_p41_151/witnesses/p137_K7.txt'),
             (229, 'notes/research/2026-12-12_wave23_largep/witnesses/p229_K8_singer_291_1.txt'),
             (283, 'notes/research/2026-12-12_wave23_largep/witnesses/p283_K8_singer_367_1.txt'),
             (461, 'notes/research/2026-12-12_wave25_cap8_401/witnesses/p461_K8_singer_571_1.txt'),
             (167, 'notes/research/2026-12-12_wave24_kcensus/witnesses/p167_K8_kr_3.txt')]:
    pl = Plane(p)
    T = read_set(os.path.join(REPO, f), p)
    LT = pl.loads(T)
    tang = {}
    for t in T:
        ls = pl.lines_through(t)
        tang[t] = [pl.unindex(int(l)) for l in ls[LT[ls] == 1]]
    ks = sorted(set(len(v) for v in tang.values()))
    for kk in ks[:3]:
        cand = [t for t in T if len(tang[t]) == kk]
        if kk == 0:
            continue
        trials = 3000
        ok = ok1 = 0
        for _ in range(trials):
            if _ % 50 == 0:
                ab, E = random_smooth_cubic(p, rng)
                LE = pl.loads(E)
            g = rand_g(p, rng)
            gi = ginv(g, p)
            t = rng.choice(cand)
            lines = np.array(tang[t], dtype=np.int64)
            img = pl.index(pl.normv(lines @ gi))  # line l -> l g^{-1}
            v = LE[img]
            if np.all(v >= 1):
                ok += 1
                if np.any(v == 1):
                    ok1 += 1
        print('%4d %-28s k=%2d n=%d  %.4f  %.4f  %.4f  %.4f' % (p, os.path.basename(f), kk, trials, ok / trials, (2 / 3) ** kk,
                                                           ok1 / trials, (2 / 3) ** kk - (1 / 6) ** kk))
        sys.stdout.flush()
