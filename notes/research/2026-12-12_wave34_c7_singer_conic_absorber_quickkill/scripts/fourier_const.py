"""Complete character sums behind phi.  For a nondegenerate dual conic S (normalised chi(-det S) = +1) let
u_j = chi(r_j S r_j^T), j in Z_N (r_j = coordinates of Singer line j).  For a union A of H-cosets of lines,
#non-external(A) = (|A| + sum_{j in A} u_j + #tangents(A)) / 2.  The coset sums are averages of the Fourier
coefficients U(k) = sum_j u_j e(-kj/N) over the frequencies k in d Z_N.  We print, for random conics,
U(0)/p (should be exactly 1), max_{k != 0} |U(k)| / p (the 'Deligne constant' c0 at this p), and the rms/p.
usage: fourier_const.py p NCONICS seed
"""
import sys, json, numpy as np
import conic_lib as C, census

p, NC, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
N = p * p + p + 1
D, abc = census.getD(p)
R = C.singer_lines(p, abc, [0], 1)          # all N lines, r_j for j = 0..N-1
F = C.features(R, p); leg = C.legendre_table(p)
nsq = next(x for x in range(2, p) if leg[x] == -1)
rng = np.random.default_rng(seed)
out = []
while len(out) < NC:
    s = rng.integers(0, p, 6)
    s = C.normalise(s, p, nsq)
    if s is None: continue
    u = leg[np.fmod(F @ np.asarray(s, np.float64), p).astype(np.int64)].astype(np.float64)
    U = np.fft.fft(u)
    a = np.abs(U[1:])
    out.append((float(U[0].real / p), float(a.max() / p), float(np.sqrt((a ** 2).mean()) / p)))
o = np.array(out)
print(json.dumps(dict(p=p, nconics=NC, U0_over_p=[float(o[:, 0].min()), float(o[:, 0].max())],
                      c0_max=float(o[:, 1].max()), c0_median=float(np.median(o[:, 1])), rms_over_p=float(o[:, 2].mean()))))
