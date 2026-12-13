# Orbit classification of the enumerated B0 / Ble2 models under G (and Frobenius), with invariants and the
# (sigma, delta) column description for B0:  column x = {f(x), g(x)}, sigma = f + g, delta = (f - g)^2.
import sys, json, collections
from common import parse, Geo, interp
q, shape, fn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
geo = Geo(q); F = geo.F
models = parse(fn, q, shape)
key = lambda A, I: (tuple(sorted(A)), tuple(sorted(I)))
pool = set(key(*mi) for mi in models)
orbits = []
seen = set()
for (A, I) in models:
    k0 = key(A, I)
    if k0 in seen: continue
    orb = set(geo.img(g, A, I) for g in geo.G)
    seen |= (orb & pool)
    orbits.append((k0, len(orb), orb))
print(f"q={q} shape={'B0' if shape==0 else 'Ble2'} models(SB)={len(models)} orbits={len(orbits)} |G|={len(geo.G)}")
res = []
def deg_mod_lin(c):
    d = max([i for i, t in enumerate(c) if t and i >= 2], default=-1); return d
for (A, I), osz, orb in orbits:
    L = geo.loads(A, I); s = len(A) + len(I)
    spec = collections.Counter(L[q:q + q * q])   # non-vertical affine lines
    colsz = tuple(L[:q])
    info = dict(size=s, k=len(I), stab=len(geo.G) // osz, cols=colsz, nonvert_spec=dict(sorted(spec.items())), A=A, I=I)
    if shape == 0:
        # best representative: minimise (deg sigma mod linear, number of distinct delta values, deg delta)
        best = None
        for (A2, I2) in orb:
            col = collections.defaultdict(list)
            for (x, y) in A2: col[x].append(y)
            sig = [F.add[col[x][0]][col[x][1]] for x in range(q)]
            dl = [F.mul[F.sub[col[x][0]][col[x][1]]][F.sub[col[x][0]][col[x][1]]] for x in range(q)]
            cs, cd = interp(F, sig), interp(F, dl)
            dd = max([i for i, t in enumerate(cd) if t], default=-1)
            sc = (deg_mod_lin(cs), len(set(dl)), dd)
            if best is None or sc < best[0]: best = (sc, A2, I2, cs, cd, sig, dl)
        sc, A2, I2, cs, cd, sig, dl = best
        info.update(rep_A=A2, rep_I=I2, sigma=sig, delta=dl, sigma_coef=cs, delta_coef=cd, score=sc)
    res.append(info)
res.sort(key=lambda d: (d['k'], d['size'], -d['stab']))
for i, d in enumerate(res):
    print(i, {k: v for k, v in d.items() if k not in ('A', 'rep_A')})
json.dump(res, open(sys.argv[4], 'w'))
