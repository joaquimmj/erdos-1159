"""Orbit classification of B0 / Ble2 models under G = {(x,y) -> (a x^phi + c, b y^phi + m x^phi + d)}
(AGL(1,q) x shear x Frobenius; it fixes R = (0:1:0) and ell_inf).  Orbits are of flagged pairs (S, ell_inf).

usage: classify.py q model_file [model_file ...] > report
Point indices: affine (x, y) -> x*q + y; slope point (m) -> q*q + m.

Per orbit it reports |S|, k = |I|, column sizes, |Stab_G|, and for B0-type columns (all columns of size 2)
the char-3 additive invariants:
  sigma(x) = f(x) + g(x), delta(x) = (f(x) - g(x))^2 on column x = {f(x), g(x)};
  type L  : sigma in span{1, x}                 (G-invariant class)
  type X3 : sigma in span{1, x, x^p} with nonzero x^p coefficient  (G-invariant class; q = 9 only)
  type O  : otherwise;  deg(sigma) is also given (minimum over the orbit);
  addpair : there is an affine-additive F in span{1, x, x^p} with F(x) in column x for all x
            (then both f = F and g = sigma - F are affine-additive);
  dconst  : the F_p-directions alpha such that delta is constant on every coset x + F_p*alpha;
  transl  : number of nonzero pure translations x -> x + c, y -> y + m'x + d (a = b = 1, phi = id)
            in Stab_G(S) (an additive symmetry)."""
import itertools, json, os, sys
from collections import Counter
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from gf import GF


def group(F):
    q = F.q
    phis = [lambda t: t] + ([F.frob] if q != F.p else [])
    els = []
    for pi, phi in enumerate(phis):
        for a in range(1, q):
            for c in range(q):
                for b in range(1, q):
                    for m in range(q):
                        for d in range(q):
                            els.append((pi, a, c, b, m, d))
    return phis, els


def point_maps(F, phis, els):
    q = F.q
    M, A, inv = F.mul, F.add, F.inv
    n = q * q + q
    P = np.zeros((len(els), n), dtype=np.int16)
    for gi, (pi, a, c, b, m, d) in enumerate(els):
        phi = phis[pi]
        row = P[gi]
        for x in range(q):
            xp = phi(x)
            X = A[M[a][xp]][c]
            for y in range(q):
                Y = A[A[M[b][phi(y)]][M[m][xp]]][d]
                row[x * q + y] = X * q + Y
        for m0 in range(q):
            row[q * q + m0] = q * q + M[A[M[b][phi(m0)]][m]][inv[a]]
    return P


def model_points(mod, q):
    pts = [x * q + y for x, cm in enumerate(mod["cols"]) for y in range(q) if cm >> y & 1]
    pts += [q * q + m for m in mod["I"]]
    return tuple(sorted(pts))


def poly_coeffs(F, vals):
    """coefficients c_0..c_{q-1} of the unique polynomial of degree < q with the given values."""
    q = F.q
    c = [0] * q
    c[0] = vals[0]
    for j in range(1, q):
        s = 0
        for x in range(q):
            s = F.add[s][F.mul[vals[x]][F.pw(x, q - 1 - j)]]
        c[j] = F.neg[s]
    # check
    for x in range(q):
        v = 0
        for j in range(q):
            v = F.add[v][F.mul[c[j]][F.pw(x, j)]]
        assert v == vals[x]
    return c


def invariants(F, pts):
    q, p = F.q, F.p
    cols = [[] for _ in range(q)]
    I = []
    for t in pts:
        if t < q * q:
            cols[t // q].append(t % q)
        else:
            I.append(t - q * q)
    res = {"size": len(pts), "k": len(I), "colsizes": "".join(str(len(c)) for c in sorted(cols, key=len))}
    if any(len(c) != 2 for c in cols):
        return res
    sig = [F.add[c[0]][c[1]] for c in cols]
    dl = [F.mul[F.sub[c[0]][c[1]]][F.sub[c[0]][c[1]]] for c in cols]
    co = poly_coeffs(F, sig)
    deg = max([j for j in range(q) if co[j]] or [0])
    addmon = {0, 1} | ({p} if q != p else set())
    if all(co[j] == 0 for j in range(q) if j not in {0, 1}):
        typ = "L"
    elif all(co[j] == 0 for j in range(q) if j not in addmon):
        typ = "X3"
    else:
        typ = "O"
    # affine-additive pair
    addpair = False
    if q != p:
        for c0, c1, c3 in itertools.product(range(q), repeat=3):
            if all(F.add[F.add[c0][F.mul[c1][x]]][F.mul[c3][F.pw(x, p)]] in cols[x] for x in range(q)):
                addpair = True
                break
    else:
        for c0, c1 in itertools.product(range(q), repeat=2):
            if all(F.add[c0][F.mul[c1][x]] in cols[x] for x in range(q)):
                addpair = True
                break
    # delta constant on F_p-cosets: directions alpha (one representative per F_p-line)
    dirs = []
    seen = set()
    for al in range(1, q):
        line = frozenset(F.mul[t][al] for t in range(p))
        if line in seen:
            continue
        seen.add(line)
        if all(dl[F.add[x][F.mul[t][al]]] == dl[x] for x in range(q) for t in range(p)):
            dirs.append(al)
    res.update({"sigma_type": typ, "deg_sigma": deg, "sigma_coeffs": co, "addpair": addpair,
                "delta_const_dirs": dirs, "delta": dl})
    return res


def main():
    q = int(sys.argv[1])
    F = GF(q)
    models = []
    for fn in sys.argv[2:]:
        with open(fn) as f:
            for line in f:
                if line.strip():
                    models.append((fn, json.loads(line)))
    phis, els = group(F)
    P = point_maps(F, phis, els)
    keyof = {}
    for fn, mod in models:
        keyof.setdefault(model_points(mod, q), []).append(os.path.basename(fn))
    orbit_of = {}
    orbits = []
    trans_idx = [gi for gi, (pi, a, c, b, m, d) in enumerate(els) if pi == 0 and a == 1 and b == 1 and c != 0]
    for key in keyof:
        if key in orbit_of:
            continue
        arr = np.sort(P[:, list(key)], axis=1)
        imgs = {tuple(r) for r in arr.tolist()}
        stab = sum(1 for r in arr.tolist() if tuple(r) == key)
        oi = len(orbits)
        members = [k for k in imgs if k in keyof]
        for k in members:
            orbit_of[k] = oi
        rows = arr.tolist()
        ntrans = sum(1 for gi in trans_idx if tuple(rows[gi]) == key)
        # min deg sigma over the orbit (only meaningful for B0-type)
        inv0 = invariants(F, key)
        mindeg = None
        if "deg_sigma" in inv0:
            mindeg = min(invariants(F, k)["deg_sigma"] for k in members)
        inv0.update({"orbit_size": len(imgs), "stab": stab, "n_models_in_files": len(members),
                     "files": dict(Counter(f for k in members for f in keyof[k])),
                     "min_deg_sigma_over_listed": mindeg, "pure_translations_in_stab": ntrans,
                     "rep": list(key)})
        orbits.append(inv0)
    assert sum(o["n_models_in_files"] for o in orbits) == len(keyof)
    print(json.dumps({"q": q, "group_order": len(els), "n_models": len(keyof), "n_orbits": len(orbits),
                      "orbits": orbits}))


if __name__ == "__main__":
    main()
