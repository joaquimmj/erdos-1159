#!/usr/bin/env python3
"""Soundness / non-vacuity test of cnf4.build on real cap-4 sets (Klein q=11, PG(2,7) sets).
For random frames (line l, V in l cap S, random collineation), parameters are read off the real set; the real set
must satisfy the CNF, and each single tightening (made false for the real set) must make CNF + real set UNSAT.
usage: test4.py setfile p [trials]"""
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cnf4 import build
from pysat.solvers import Cadical153
fn, p = sys.argv[1], int(sys.argv[2]); trials = int(sys.argv[3]) if len(sys.argv) > 3 else 6
random.seed(1)
def nrm(v):
    v = [x % p for x in v]
    for x in v:
        if x: i = pow(x, p - 2, p); return tuple(y * i % p for y in v)
S0 = {nrm(list(map(int, l.split()))) for l in open(fn) if l.strip() and not l.startswith('#')}
PTS = sorted({nrm(v) for v in itertools.product(range(p), repeat=3) if any(v)})
dot = lambda a, b: sum(x * y for x, y in zip(a, b)) % p
det = lambda M: (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1]) - M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0]) + M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])) % p
def key(v):
    if v[2]: i = pow(v[2], p - 2, p); return ('A', v[0] * i % p, v[1] * i % p)
    if v[0]: return ('I', v[1] * pow(v[0], p - 2, p) % p)
    return ('V',)
def types(S):  # key -> (v1,v2,v3,v4) over the transformed set S (set of keys)
    L = {}
    for m in range(p):
        for c in range(p): L[('L', m, c)] = [('A', a, (m*a+c) % p) for a in range(p)] + [('I', m)]
    for c in range(p): L[('X', c)] = [('A', c, b) for b in range(p)] + [('V',)]
    L[('l',)] = [('I', m) for m in range(p)] + [('V',)]
    sz = {n: sum(k in S for k in pts) for n, pts in L.items()}
    assert all(1 <= v <= 4 for v in sz.values())
    th = {}
    for n, pts in L.items():
        for k in pts: th.setdefault(k, []).append(sz[n])
    return {k: tuple(sum(1 for x in v if x == j) for j in (1, 2, 3, 4)) for k, v in th.items()}, sz
nt = 0
for trial in range(trials):
    while True:
        L = random.choice(PTS); onl = [P for P in S0 if dot(P, L) == 0]
        if not onl: continue
        V = random.choice(onl)
        r1 = random.choice([w for w in PTS if dot(w, V) == 0 and nrm(w) != L])
        M = [list(r1), [random.randrange(p) for _ in range(3)], list(L)]
        if det(M): break
    S = {key(nrm([dot(r, X) for r in M])) for X in S0}
    assert ('V',) in S and len(S) == len(S0)
    ty, sz = types(S)
    outinf = [m for m in range(p) if ('I', m) not in S]
    spec_m = random.sample(outinf, min(2, len(outinf)))
    spec = {m: [sz[('L', m, c)] for c in range(p)] for m in spec_m}
    qset = [m for m in range(p) if m not in spec_m]; nq = sum(('I', m) in S for m in qset)
    Sty = [ty[k] for k in S]; Oty = {k: ty[k] for k in ty if k not in S}
    v4lo, v4hi = min(t[3] for t in Sty), max(t[3] for t in Sty); tmin = min(t[0] for t in Sty); bth = tmin + 1
    nb = sum(t[0] < bth for t in Sty)
    allowed = {(t[2], t[3]) for t in Oty.values()}
    infocc = {(Oty[('I', m)][2], Oty[('I', m)][3]) for m in qset if ('I', m) not in S}
    inf_forbid = allowed - infocc
    base = dict(p=p, s=len(S), spec=spec, qset=qset, nq=nq, v4lo=v4lo, v4hi=v4hi, tmin=tmin, bth=bth, nb=nb,
                allowed=allowed, inf_forbid=inf_forbid)
    def run(**kw):
        a = dict(base); a.update(kw); cnf, qv, lit = build(**a)
        units = [(v if k in S else -v) for k, v in lit.items() if v is not None and k[0] == 'A']
        units += [(qv[m] if ('I', m) in S else -qv[m]) for m in qv]
        with Cadical153(bootstrap_with=cnf.cl) as sv: return sv.solve(assumptions=units)
    assert run(), ('real set rejected', trial)
    tight = []
    affocc = {(t[2], t[3]) for k, t in Oty.items() if k[0] == 'A'}
    pr = random.choice(sorted(affocc)); tight.append(('allowed-' + str(pr), dict(allowed=allowed - {pr})))
    tight.append(('nb+1', dict(nb=nb + 1)))
    if nb: tight.append(('nb-1', dict(nb=nb - 1)))
    tight.append(('tmin+1', dict(tmin=tmin + 1, bth=tmin + 2, nb=sum(t[0] < tmin + 2 for t in Sty))))
    if v4lo < v4hi: tight.append(('v4lo+1', dict(v4lo=v4lo + 1)))
    tight.append(('v4hi-1', dict(v4hi=v4hi - 1, v4lo=min(v4lo, v4hi - 1))))
    m0 = spec_m[0]; ns = list(spec[m0]); i = random.randrange(p); j = random.randrange(p)
    if ns[i] != ns[j]: ns[i], ns[j] = ns[j], ns[i]; tight.append(('spec-swap', dict(spec={**spec, m0: ns})))
    if infocc: pr2 = random.choice(sorted(infocc)); tight.append(('inf_forbid+' + str(pr2), dict(inf_forbid=inf_forbid | {pr2})))
    for name, kw in tight:
        r = run(**kw); assert not r, ('tightening accepted', trial, name)
    nt += len(tight)
    # lean mode (the Theorem T4 CNF): real set accepted; wrong spec, wrong nq, wrong s rejected
    assert run(lean=True), ('lean: real set rejected', trial)
    for name, kw in [t for t in tight if t[0] == 'spec-swap'] + [('nq+1', dict(nq=nq + 1, s=len(S) + 1))] + ([('nq-1', dict(nq=nq - 1, s=len(S) - 1))] if nq else []):
        assert not run(lean=True, **kw), ('lean: tightening accepted', trial, name); nt += 1
    print(f'trial {trial}: |l cap S|={nq+1} spec={spec_m} v4=[{v4lo},{v4hi}] tmin={tmin} nb={nb} allowed={sorted(allowed)} inf_forbid={sorted(inf_forbid)}: real set SAT, {len(tight)} tightenings UNSAT')
print(f'OK {fn}: {trials} frames, real set accepted in all, {nt} tightenings rejected')
