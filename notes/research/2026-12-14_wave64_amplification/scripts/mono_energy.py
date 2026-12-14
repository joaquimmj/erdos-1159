"""Angle (b): additive coincidences versus line loads for monomial graphs y = x^t.
For each exponent t (2 <= t <= q-2) over GF(q): E(t) = additive energy of the graph
G_t = {(x, x^t)} in (F_q^2, +), normalised by q^3 (E = q^3 iff G_t is a subgroup, i.e. x^t additive),
and cap(t) = max number of points of G_t on an affine line.
Over a prime field the claim tested is: E(t)/q^3 large  =>  cap(t) large (Proposition B2).
Over GF(27), GF(32) the Frobenius exponents give E = q^3 with cap <= 3 (resp. 2).
Usage: python3 mono_energy.py p r
"""
import sys, json
import numpy as np
from ff import GF

def stats(F, t):
    q = F.q
    xs = np.arange(q)
    f = np.array([F.pw(int(x), t) for x in xs])
    # energy: r(v) = #{(a,b): a+b = v1, f(a)+f(b) = v2}
    s1 = F.add[xs[:, None], xs[None, :]]
    s2 = F.add[f[:, None], f[None, :]]
    r = np.bincount((s1 * q + s2).ravel(), minlength=q * q)
    E = int((r.astype(np.int64) ** 2).sum())
    # line loads: y = s x + h  <=> f(x) - s x = h
    cap = 1
    for s in range(q):
        h = F.sub[f, F.mul[s][xs]]
        cap = max(cap, int(np.bincount(h, minlength=q).max()))
    return E, cap

if __name__ == '__main__':
    p, r = int(sys.argv[1]), int(sys.argv[2])
    F = GF(p, r)
    q = F.q
    rows = []
    for t in range(2, q - 1):
        E, cap = stats(F, t)
        rows.append((t, E / q ** 3, cap))
    rows.sort(key=lambda x: -x[1])
    bycap = {}
    for t, e, c in rows:
        if c not in bycap or e > bycap[c][1]:
            bycap[c] = (t, e)
    out = dict(q=q, random_level=2 / q, top=[(t, round(e, 4), c) for t, e, c in rows[:8]],
               max_energy_by_cap={int(c): (t, round(e, 4)) for c, (t, e) in sorted(bycap.items())})
    print(json.dumps(out))
    with open('out/mono_energy.jsonl', 'a') as fh:
        fh.write(json.dumps(out) + '\n')
