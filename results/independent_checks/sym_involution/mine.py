#!/usr/bin/env python3
"""Independent re-derivation: no <g>-invariant S in PG(2,13), g=diag(-1,1,1), with 1<=|S∩L|<=4 for all lines L.
All involutions of PGL(3,q), q odd, are homologies, conjugate to g. Cases: S∩F up to N=C(g)={diag(1,B)}."""
import itertools, random, json, sys
q, C = 13, 4
def nm(v):
    v = [x % q for x in v]
    for x in v:
        if x: i = pow(x, -1, q); return tuple(y * i % q for y in v)
P = sorted({nm(v) for v in itertools.product(range(q), repeat=3) if any(v)}); I = {p: i for i, p in enumerate(P)}
L = [[i for i, p in enumerate(P) if sum(a*b for a, b in zip(l, p)) % q == 0] for l in P]
g = lambda p: nm((-p[0], p[1], p[2]))
orb, var = [], {}
for p in P:
    if p in var: continue
    o = sorted({p, g(p)}); orb.append(o)
    for x in o: var[x] = len(orb)
nv = len(orb); assert nv == 99
F = [var[p] for p in P if g(p) == p]; assert len(F) == 15
base = []
for l in L:
    vs = [var[P[i]] for i in l]
    base.append(sorted(set(vs)))
    base += [sorted({-v for v in T}) for T in {tuple(sorted(set(c))) for c in itertools.combinations(vs, C + 1)} if True]
# dedupe: a 5-subset of points whose var multiset gives a clause; dedupe by set
base = [list(c) for c in {tuple(c) for c in base}]
# group N acting on vars
GL2 = [B for B in itertools.product(range(q), repeat=4) if (B[0]*B[3]-B[1]*B[2]) % q]
assert len(GL2) == 26208
def act(B):
    s = [0]*(nv+1)
    for p in P:
        im = nm((p[0], B[0]*p[1]+B[1]*p[2], B[2]*p[1]+B[3]*p[2]))
        s[var[p]] = var[im]
    return tuple(s)
perms = sorted(set(act(B) for B in GL2)); print('distinct perms', len(perms))
# automorphism check of base: each perm maps the clause set to itself (sampled)
bs = {tuple(sorted(c)) for c in base}
for s in random.Random(0).sample(perms, 20):
    assert all(tuple(sorted((1 if x > 0 else -1)*s[abs(x)] for x in c)) in bs for c in base)
seen, cases = set(), []
for k in range(6):
    for U in itertools.combinations(F, k):
        U = frozenset(U)
        if U in seen: continue
        o = {frozenset(s[x] for x in U) for s in perms}; seen |= o; cases.append((U, len(o)))
assert sum(m for _, m in cases) == sum(1 for k in range(6) for _ in itertools.combinations(F, k)) == 4944
print('cases', len(cases))
rnd = random.Random(7)
meta = []
for ci, (U, m) in enumerate(cases + [(None, None)]):
    cl = [list(c) for c in base]; top = nv
    if U is None:
        cl += [list(T) for T in itertools.combinations(F, 10)]
    else:
        cl += [[x] if x in U else [-x] for x in F]
        st = [s for s in perms if frozenset(s[x] for x in U) == U]
        for s in (st if len(st) <= 300 else rnd.sample(st, 300)):
            # x <=lex x∘s over order 1..nv: e = prefix-equal
            e = top = top + 1; cl.append([e])
            for i in range(1, nv + 1):
                j = s[i]
                if j == i: continue
                cl.append([-e, -i, j])          # e -> x_i <= x_j
                top += 1; n2 = top
                cl += [[-e, -i, n2], [-e, j, n2]]  # e & x_i==x_j -> n2
                e = n2
    fn = f'cnf/m{ci:02d}.cnf'
    with open(fn, 'w') as f:
        f.write(f'p cnf {top} {len(cl)}\n' + ''.join(' '.join(map(str, c)) + ' 0\n' for c in cl))
    meta.append(dict(case=ci, U=None if U is None else sorted(U), orbit=m))
json.dump(dict(F=F, cases=meta), open('cases.json', 'w'))
print(meta)
