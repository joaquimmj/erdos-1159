"""Singer model, exact: centred loads l = L - Lbar on the N lines satisfy
   sum_l l^3 = N^-2 sum_{a+b+c=0, a,b,c != 0} Lh(a) Lh(b) Lh(c),  Lh(a) = Sh(a) conj(Dh(a)), |Dh(a)| = sqrt(q).
The phase-blind (triangle-inequality) bound is B3 = N^-2 q^{3/2} sum_{a+b+c=0, !=0} |Sh(a)||Sh(b)||Sh(c)|.
Prints the exact third central load moment, the identity check, B3 and the overshoot B3/|sum l^3|; also
checks the incidence Gram identity A_S A_S^T = qI + J on the same sets.
usage: python3 phaseblind.py  (uses witness files listed in the script, and random sets)"""
import sys, os
import numpy as np
import pg, sets

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 4)
FILES = {
    31: "notes/research/2026-12-10_wave15_growth_squareorder/W15-growth/wit/p31_K5_singer_3_1.txt",
    59: "notes/research/2026-12-13_wave52_asymmetric_witnesses/witnesses/p59_C7_f1_r0.txt",
    71: "notes/research/2026-12-13_wave52_asymmetric_witnesses/witnesses/p71_C7_f1_r0.txt",
    101: "notes/research/2026-12-11_sweep_p41_151/witnesses/p101_K7.txt",
}


def analyse(P, lab, S, tag):
    N, q = P.N, P.q
    D = lab[P.Lp[0]]
    f = np.zeros(N); f[lab[np.asarray(S)]] = 1
    d = np.zeros(N); d[D] = 1
    Sh, Dh = np.fft.fft(f), np.fft.fft(d)
    # loads on translates: L(k) = sum_x f(x) d(x-k)  -> Lh = Sh * conj(Dh)
    Lk = np.rint(np.real(np.fft.ifft(Sh * np.conj(Dh)))).astype(int)
    loads = P.loads(S)
    assert sorted(Lk) == sorted(loads), "Singer load mismatch"
    l = Lk - Lk.mean()
    m3 = float((l ** 3).sum())
    Lh = Sh * np.conj(Dh); Lh[0] = 0
    lt = np.fft.ifft(Lh)  # = l
    m3f = float(np.real((lt ** 3).sum()))
    g = np.abs(Sh); g[0] = 0
    gt = np.fft.ifft(g) * N  # sum_a g(a) e(ax/N)
    tri = float(np.real((gt ** 3).sum())) / N  # sum_{a+b+c=0} g g g
    B3 = q ** 1.5 * tri / N ** 2
    # Gram identity
    A = np.zeros((len(S), N), dtype=np.int64)
    Sl = list(S)
    pos = {x: i for i, x in enumerate(Sl)}
    for li in range(N):
        for x in P.Lp[li]:
            if x in pos:
                A[pos[x], li] = 1
    G = A @ A.T
    gram_ok = bool(np.all(G == q * np.eye(len(S), dtype=np.int64) + 1))
    K = len(S) * (q + 1) / N
    print(f"{tag}\tq={q}\ts={len(S)}\tsum_l3={m3:.1f}\tfourier={m3f:.1f}\tPoissonNK={N*K:.1f}\tB3={B3:.4g}\tovershoot={B3/abs(m3):.1f}\tq/K^1.5={q/K**1.5:.1f}\tgram_qI+J={gram_ok}", flush=True)


rng = np.random.default_rng(7)
for q in (9, 27, 13, 31, 59, 71, 101):
    P = pg.Plane(q)
    lab = pg.singer_labels(P)
    if q in FILES:
        S = sets.load_witness(P, os.path.join(ROOT, FILES[q]))
        analyse(P, lab, S, "witness")
    if q in (9, 27):
        g = next(x for x in range(2, q) if P.F.log[x] % 2 == 1)
        S = sets.twograph(P, 1, g)
        analyse(P, lab, S, "twograph")
    s = int(round(2.5 * q))
    S = sorted(int(x) for x in rng.choice(P.N, s, replace=False))
    analyse(P, lab, S, "random")
