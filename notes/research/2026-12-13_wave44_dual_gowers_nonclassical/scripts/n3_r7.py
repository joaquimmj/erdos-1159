"""N3 strata for the two-graph (1..4)-set at q = 3^7 = 2187 (|G| = 3^14), by sampling.
h is computed point-by-point (no q x q addition table)."""
import sys
import time
import numpy as np
sys.dont_write_bytecode = True
from gf import GF
import dualgowers as D

r = int(sys.argv[1]) if len(sys.argv) > 1 else 7
nsv = int(sys.argv[2]) if len(sys.argv) > 2 else 200
nsr = int(sys.argv[3]) if len(sys.argv) > 3 else 200
rng = np.random.default_rng(7)
t = time.time()
F = GF(3, r)
q = F.q
X = np.arange(q)
cube = np.array([F.pw(x, 3) for x in range(q)])
pts = set()
for x in range(q):
    pts.add((x, int(cube[x])))
    pts.add((x, int(F.neg[cube[x]])))
P = np.array(sorted(pts))
h = np.zeros((q, q))
for m in range(q):
    mx = F.mul[m, P[:, 0]]
    b = F.addv(P[:, 1], F.neg[mx])        # b = y - m x
    np.add.at(h[m], b, 1)
# point at infinity is the vertical point: does not affect h on (m,b)
print(f'q={q}: |S| = {len(P)+1}, affine loads range {h.min():.0f}..{h.max():.0f}  ({time.time()-t:.0f}s)', flush=True)
f = D.group_array(F, h)
f = f - f.mean()
v = float((f ** 2).mean())
G = f.size


def u(tt):
    return D._u2_4(f * D._roll(f, tt))


t0 = D._u2_4(f * f) / G / v ** 4
vals_v, vals_r = [], []
t1 = time.time()
while len(vals_v) < nsv:
    tb = tuple(int(rng.integers(3)) for _ in range(r))
    if any(tb):
        vals_v.append(u((0,) * r + tb))
while len(vals_r) < nsr:
    tt = tuple(int(rng.integers(3)) for _ in range(2 * r))
    if any(tt[:r]):
        vals_r.append(u(tt))
sv = (q - 1) * np.mean(vals_v) / G / v ** 4
sr = (G - q) * np.mean(vals_r) / G / v ** 4
sev = (q - 1) * np.std(vals_v) / np.sqrt(nsv) / G / v ** 4
ser = (G - q) * np.std(vals_r) / np.sqrt(nsr) / G / v ** 4
print(f'q={q} two-graph: N3 = {t0+sv+sr:.3f} = t0 {t0:.3f} + vertical {sv:.3f}(+-{sev:.3f}) + rest {sr:.3f}(+-{ser:.3f}); '
      f'rho3 = (N3/|G|)^(1/8) = {((t0+sv+sr)/G)**0.125:.3f}  ({time.time()-t1:.0f}s for {nsv+nsr} shifts)', flush=True)
