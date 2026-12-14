"""Relativisation check: x-centred character sums for S_A(q, nu) in characteristic 3.
X = smooth locus of y = x^3 (points (u, u^3)), R' = {(a, nu a^3): a != 0}.
f_P(u) = chi((u - a)(u - beta)), beta^3 = nu a^3 (exact: chi(slope of line x_u P)).
Reports, for nu = -1 and nu primitive:
  F(u) = sum_P f_P(u) (values), pair sums C(P,P') (max |.| and interference count),
  k-fold product sums for random k-tuples (k = 3, 4) against (2k-2) sqrt(q) + 2k.
Also verifies f_P(u) = chi(slope) directly against the field (sanity).
"""
import json, sys
import numpy as np
from plane import GF

def run(r, which, rng):
    F = GF(3, r); q = F.q
    # primitive element: order q-1
    def order(g):
        x, k = g, 1
        while x != 1:
            x = int(F.mul[x, g]); k += 1
        return k
    if which == "minus1":
        nu = int(F.neg[1])
    else:
        nu = next(g for g in range(2, q) if order(g) == q - 1)
    gamma = F.cbrt_map[nu]
    a = np.arange(1, q); beta = F.mul[gamma, a]
    u = np.arange(q)
    f = F.chi[F.mul[F.sub[u[None, :], a[:, None]], F.sub[u[None, :], beta[:, None]]]]
    # sanity: chi(slope) for u not in {a, beta}
    b = F.mul[nu, F.pw(a, 3)]
    num = F.sub[b[:, None], F.pw(u, 3)[None, :]]
    den = F.sub[a[:, None], u[None, :]]
    ok = den != 0
    slope = np.where(ok, F.mul[num, F.inv[np.where(ok, den, 1)]], 0)
    g = np.where(ok, F.chi[slope], 0)
    assert (g == f).all()
    C = f @ f.T
    off = C[~np.eye(len(a), dtype=bool)]
    bound2 = 2 * q ** 0.5 + 4
    res = dict(q=q, nu=which, gamma_order=order(gamma), F_values=sorted(set(f.sum(0).tolist())),
               pair_max=int(np.abs(off).max()), pair_bound_2sqrtq_plus_4=bound2,
               pairs_above_bound=int((np.abs(off) > bound2).sum() // 2))
    for k in (3, 4):
        worst = 0.0
        for _ in range(4000):
            idx = rng.choice(len(a), k, replace=False)
            s = abs(int(np.prod(f[idx], axis=0).sum()))
            worst = max(worst, s / ((2 * k - 2) * q ** 0.5 + 2 * k))
        res[f"k={k} max |sum| / ((2k-2)sqrt q + 2k) over 4000 random tuples"] = round(worst, 3)
    return res

if __name__ == "__main__":
    rng = np.random.default_rng(7)
    out = open(sys.argv[1] if len(sys.argv) > 1 else "../out/relativize.jsonl", "w")
    for r in (3, 4, 5, 6):
        for which in ("minus1", "primitive"):
            if which == "minus1" and r % 2 == 0:
                continue  # -1 is a square for even r
            d = run(r, which, rng); print(json.dumps(d)); out.write(json.dumps(d) + "\n")
