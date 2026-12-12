import numpy as np, sys
from level2 import Level2
def merged_key(L2, k):
    x, y = L2.reps[k]
    t = L2.ty
    # incidence-only relation key
    if len(x) == 0: return ('E', len(y))
    if len(x) == 1:
        return L2.key(x, y)
    # x pair
    if len(y) == 0: return ('Q', 'E')
    if len(y) == 1:
        (u,) = tuple(y)
        a, b = tuple(x)
        if u in x: return ('Q', 'P', 'in')
        return ('Q', 'P', 'col' if L2.pl.det3(a, b, u) == 0 else 'off')
    if x == y: return ('Q', 'Q', 'eq')
    U = x | y
    if len(U) == 3:
        return ('Q', 'Q', 3, t(U)[1])
    tt = t(U)
    if tt[1] == 'C': return ('Q', 'Q', 'C')
    if tt[1] == 'Q': return ('Q', 'Q', 'F')
    # T31: which pair lies inside the collinear triple
    a, b = tuple(x)
    c, d = tuple(y)
    if L2.pl.det3(a, b, c) == 0 or L2.pl.det3(a, b, d) == 0: return ('Q', 'Q', 'T', 'x-in')
    return ('Q', 'Q', 'T', 'y-in')
p = int(sys.argv[1])
L2 = Level2(p, verbose=False)
mk = [merged_key(L2, k) for k in range(L2.d)]
keys = sorted(set(mk), key=str)
print('d', L2.d, 'merged', len(keys))
# merged basis in regular rep coordinates: sum of A_i -> vector e_i; product via structure constants
P = L2.P  # P[i,j,k]
d = L2.d
grp = {kk: [i for i in range(d) if mk[i] == kk] for kk in keys}
ok = True
for a in keys:
    for b in keys:
        prod = np.zeros(d)
        for i in grp[a]:
            for j in grp[b]:
                prod += P[i, j, :]
        # prod must be constant on each merged group
        for c in keys:
            vals = prod[grp[c]]
            if np.ptp(vals) != 0: ok = False; print('not coherent', a, b, c, vals)
print('coherent', ok)
