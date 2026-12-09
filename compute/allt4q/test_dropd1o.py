#!/usr/bin/env python3
"""Tests of dropd1o.py (rule D1o, its docstring §§3-6).  usage (any cwd): python3 compute/allt4q/test_dropd1o.py [--quick]
(0) Key table: d1o_keys.tsv has the pinned sha, each K_t (t = 3, 2, 4) is a permutation of the 220 Z, `dropd1o.py --build`
    (build_key) reproduces the file byte for byte, `--table` prints it unchanged.
(1) Certificate with own code (own orderings, own image map): the drop set of the rule for each t equals the one
    recomputed here; counts 0 / 80 / 120 (t = 3 / 2 / 4), the DROP column of the table agrees; every D1 (lex) drop is a
    D1o drop for m = 1, i.e. for every s >= 26 (D1 ⊆ D1o per t).
(2) Abstract simulation of the proof: for each t, random finite families G of Z closed in the sense of Lemma R8g (every
    Z in G has, for each admissible (q, r), at least m = 1 (also m = 2) values e outside Z with zimg(Z, e, q, r) in G,
    the e chosen at random); the K_t-minimal Z of G is never dropped (the pinned keys and 20 random keys per t);
    non-vacuity: some non-minimal Z of the families are dropped.
(3) Positive control on real sets (the PG(2,7) test sets made minimal, q7_cap4, Klein's PG(2,11) set): for every P0 with
    v4 = k and every leader frame (canonical pencil, lexmin class vector), all normal forms with t in reps and every
    tangent M1 (find_T, linear algebra); in each (frame, t) group the key-min Z is NOT dropped by the rule, for the
    constructed key of that p (m = 1 and m = max(1, 2p+1-s)) and 40 uniformly random keys per t; non-vacuity.
(4) Synthetic p = 13 control with the pinned keys: random point sets S containing the units of a normal form, every point
    of S ∩ L1 \\ P0 with a tangent; all normal forms of the fixed frame over all orderings (Q1, R) with t' = t and all
    tangents M1 at Q1 (find_T); the key-min Z of the group is not dropped (m = 1); non-vacuity.
(5) Reproduction of the dropped lists of 10-33, 9-30 and 8-31 (D1o and D1o + R11d; sha256/16 of the `--dropped` output,
    pinned from the review's lists), `--idx` = the complement, every D1-dropped row (dropd1.py) is D1o-dropped."""
import hashlib, itertools, os, random, subprocess, sys
A = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(A, '..', '..'))
sys.path.insert(0, A); sys.path.insert(0, os.path.join(REPO, 'compute', 'harditems')); sys.path.insert(0, REPO + '/src')
import dropd1o as o
import dropd1 as d1
from gen_cube import plane
from test_cube import find_T, apply, load
from genh import class_rank, t_classes, frames
QUICK = '--quick' in sys.argv
fails = 0
def check(c, msg):
    global fails
    if not c: fails += 1; print('FAIL', msg, flush=True)

def run(*args):
    return subprocess.run([sys.executable, os.path.join(A, 'dropd1o.py')] + list(args), capture_output=True, text=True, check=True).stdout

# ---------- (0) key table ----------
tab = open(o.KEYS_PATH).read()
check(hashlib.sha256(tab.encode()).hexdigest()[:16] == o.KEYS_SHA16 == '17a251b6c22c0e3d', '(0) key table sha')
check(run('--build') == tab, '(0) --build does not reproduce d1o_keys.tsv')
check(run('--table') == tab, '(0) --table differs from d1o_keys.tsv')
print(f'(0) d1o_keys.tsv sha {o.KEYS_SHA16}: pinned, rebuilt byte-identical by build_key', flush=True)

# ---------- (1) certificate with own code ----------
def my_orderings(t, p):
    out = []
    for q, r, w in itertools.permutations((0, 1, t)):
        if (w - q) * pow((r - q) % p, p - 2, p) % p == t: out.append((q, r))
    return out
def my_img(Z, e, q, r, p):
    inv = pow((r - q) % p, p - 2, p)
    return tuple(sorted(((z - e) * inv) % p for z in Z))
def my_drop(p, t, Z, K, m):
    kz = K[Z]
    for q, r in my_orderings(t, p):
        ge = sum(1 for e in range(p) if e not in Z and K[my_img(Z, e, q, r, p)] >= kz)
        if ge < m: return True
    return False
p = 13; ZS = list(itertools.combinations(range(1, p), 3))
exp = {3: 0, 2: 80, 4: 120}
col = {}
for ln in tab.split('\n'):
    if ln: t_, _, z_, v_ = ln.split('\t'); col[(int(t_), tuple(map(int, z_.split(','))))] = v_ == 'DROP'
for t in (3, 2, 4):
    K = o.key(p, t)
    check(sorted(K) == ZS and sorted(K.values()) == list(range(220)), f'key t={t} not a permutation')
    dr = {Z for Z in ZS if o.d1o_drop(p, 27, t, Z)}
    check(dr == {Z for Z in ZS if my_drop(p, t, Z, K, 1)}, f't={t}: rule drop set differs from independent recomputation')
    check(dr == {Z for Z in ZS if col[(t, Z)]}, f't={t}: DROP column differs')
    check(len(dr) == exp[t], f't={t}: {len(dr)} drops, expected {exp[t]}')
    for s in range(26, 35):
        lex = {Z for Z in ZS if d1.d1_drop(p, s, t, Z)}
        check(lex <= {Z for Z in ZS if o.d1o_drop(p, s, t, Z)}, f't={t} s={s}: a D1 drop is not a D1o drop')
    print(f'(1) t={t}: D1o drops {len(dr)} of 220 (D1 lex {len({Z for Z in ZS if d1.d1_drop(p, 27, t, Z)})}, ⊆ D1o for s = 26..34), '
          f'independent recomputation equal; with m=2: {sum(my_drop(p, t, Z, K, 2) for Z in ZS)}', flush=True)

# ---------- (2) abstract simulation ----------
def rand_key(p, rng):
    Zs = list(itertools.combinations(range(1, p), 3)); rng.shuffle(Zs); return {Z: i for i, Z in enumerate(Zs)}
rng = random.Random(1159)
for t in (3, 2, 4):
    fam = viol = nonmin = ndrop = 0
    keys = [('pinned', o.key(p, t))] + [('random', rand_key(p, rng)) for _ in range(20)]
    for _ in range(100 if QUICK else 400):
        m = rng.choice((1, 1, 2)); G = {rng.choice(ZS)}; todo = list(G)
        while todo:                       # close G: each Z gets >= m chosen R8g images per admissible (q, r)
            Z = todo.pop()
            for q, r in my_orderings(t, p):
                es = [e for e in range(p) if e not in Z]
                for e in rng.sample(es, rng.randint(m, min(len(es), m + 2))):
                    W = my_img(Z, e, q, r, p)
                    if W not in G: G.add(W); todo.append(W)
        fam += 1
        for name, K in keys:
            Zmin = min(G, key=lambda W: K[W])
            if my_drop(p, t, Zmin, K, m) or o.d1o_drop(p, 2 * p + 1 - m if m > 1 else 27, t, Zmin, K):
                viol += 1; check(False, f'(2) t={t} key {name} m={m}: K-min Z {Zmin} of a closed family dropped')
            if name == 'pinned':
                for W in G:
                    if W != Zmin: nonmin += 1; ndrop += o.d1o_drop(p, 2 * p + 1 - m if m > 1 else 27, t, W, K)
    check(t == 3 or ndrop > 0, f'(2) t={t}: non-vacuity')
    print(f'(2) t={t}: {fam} closed families x {len(keys)} keys, K-min kept in all (violations {viol}); '
          f'pinned key drops {ndrop} of {nonmin} non-min Z', flush=True)

# ---------- (3) real sets ----------
def cross(a, b, p): return ((a[1]*b[2] - a[2]*b[1]) % p, (a[2]*b[0] - a[0]*b[2]) % p, (a[0]*b[1] - a[1]*b[0]) % p)
def minimalise(S, Lp):
    S = set(S)
    while True:
        free = sorted(P for P in S if all(len(L & S) >= 2 for L in Lp if P in L))
        if not free: return S
        S.remove(free[0])

def control(fname, p, rng):
    pts, idx, lines = plane(p); Lp = [frozenset(pts[i] for i in L) for L in lines]
    S = minimalise(set(load(fname, p)), Lp); s = len(S)
    sec = lambda L: len(L & S); v = lambda P, i: sum(1 for L in Lp if P in L and sec(L) == i)
    f = {P: v(P, 4) for P in S}; k = max(f.values()); crank = class_rank(p); reps = [min(c) for c in t_classes(p)]
    m = o.m_of(p, s)
    keys = {t: [('built m=1', o.build_key(p, t, 1), 1), ('built m=%d' % m, o.build_key(p, t, m), m)] +
               [('random', rand_key(p, rng), 1) for _ in range(40)] for t in reps}
    groups = viol = nonmin = nonmin_drop = 0
    for P0 in sorted(P for P in S if f[P] == k):
        tans = [L for L in Lp if P0 in L and sec(L) == 1]; four = [L for L in Lp if P0 in L and sec(L) == 4]
        if len(four) < 2: continue
        T_ = lambda L0, Q1, R, M1, L2: find_T(p, P0, next(P for P in L0 if P != P0), Q1, R, next(P for P in M1 if P != Q1), next(P for P in L2 if P != P0))
        cand = []
        for L0 in tans:
            for L1, L2 in itertools.permutations(four, 2):
                Q1, R = sorted((L1 & S) - {P0})[:2]; M1 = next(L for L in Lp if Q1 in L and L != L1)
                TS = {apply(T_(L0, Q1, R, M1, L2), P, p) for P in S}
                pen = {mm: sum(1 for P in TS if P[0] == 1 and P[1] == mm) + 1 for mm in range(p)}
                cv = []
                for mm in [0, 1] + [mm for mm in range(2, p) if pen[mm] == 4]:
                    Zm = sorted(P[2] for P in TS if P[0] == 1 and P[1] == mm); cv.append(crank((Zm[2] - Zm[0]) * pow(Zm[1] - Zm[0], -1, p)))
                cand.append((tuple(pen[mm] for mm in range(2, p)), tuple(cv), L0, L1, L2))
        mn = min(c[0] for c in cand); vm = min(c[1] for c in cand if c[0] == mn)
        for _, _, L0, L1, L2 in (c for c in cand if c[0] == mn and c[1] == vm):
            grp = {}
            for Q1, R in itertools.permutations(sorted((L1 & S) - {P0}), 2):
                for M1 in [L for L in Lp if Q1 in L and sec(L) == 1]:
                    TS = {apply(T_(L0, Q1, R, M1, L2), P, p) for P in S}
                    t = next(P[2] for P in TS if P[0] == 1 and P[1] == 0 and P[2] not in (0, 1))
                    if t not in reps: continue
                    Z = tuple(sorted(P[2] for P in TS if P[0] == 1 and P[1] == 1)); assert 0 not in Z
                    grp.setdefault(t, set()).add(Z)
            for t, zs in grp.items():
                groups += 1
                for name, K, mk in keys[t]:
                    Zmin = min(zs, key=lambda Z: K[Z])
                    if my_drop(p, t, Zmin, K, mk): viol += 1; check(False, f'{fname} P0 {P0} t {t} key {name}: min-key Z {Zmin} dropped')
                    if name == 'built m=1':
                        for Z in zs:
                            if Z != Zmin: nonmin += 1; nonmin_drop += my_drop(p, t, Z, K, 1)
    print(f'(3) {os.path.basename(fname)} p={p} s={s} k={k} m={m}: {groups} (frame,t) groups x {len(keys[reps[0]])} keys, '
          f'violations {viol}; built key drops {nonmin_drop} of {nonmin} non-min Z', flush=True)
    return nonmin_drop

rng = random.Random(2026)
files = [(REPO + '/results/test_sets/' + fn, 7) for fn in sorted(os.listdir(REPO + '/results/test_sets'))]
files += [(REPO + '/results/q7_cap4.txt', 7), (REPO + '/results/q11_cap4.txt', 11)]
check(sum(control(fn, pp, rng) for fn, pp in files) > 0, 'non-vacuity (3)')

# ---------- (4) synthetic p = 13 ----------
def synth(rng, t, Z):
    """random S in normal-form units; None if some point of S ∩ L1 \\ P0 has no tangent"""
    P0 = (0, 0, 1); S = {P0, (1, 0, 0), (1, 0, 1), (1, 0, t)} | {(1, 1, z) for z in Z}
    cols = list(range(2, 13)); rng.shuffle(cols)
    for mu in cols[:rng.randint(3, 8)]:
        for z in rng.sample(range(1, 13), rng.randint(1, 3)): S.add((1, mu, z))     # (1, mu, 0) on M1 excluded
    return S
pts, idx, lines = plane(p); Lp = [frozenset(pts[i] for i in L) for L in lines]
def on(L, P): return sum(a * b for a, b in zip(L, P)) % p == 0
nsets = 0; groups3 = 0; nonmin3 = dropped3 = 0; trials = 0
target = 150 if QUICK else 600
while nsets < target and trials < 100000:
    trials += 1
    t = rng.choice((2, 4, 2, 4, 3)); Z = tuple(sorted(rng.sample(range(1, 13), 3)))
    S = synth(rng, t, Z); P0 = (0, 0, 1)
    Lset = [L for L in Lp]
    sec = lambda L: len(L & S)
    L0 = next(L for L in Lp if all(P[0] == 0 for P in L)); L1 = next(L for L in Lp if all(P[1] == 0 for P in L))
    L2 = next(L for L in Lp if all(P[0] == P[1] for P in L))
    if sec(L0) != 1: continue
    pL1 = sorted((L1 & S) - {P0})
    tang = {Q: [L for L in Lp if Q in L and sec(L) == 1] for Q in pL1}
    if any(not v for v in tang.values()): continue
    zline = next(L for L in Lp if all(P[2] == 0 for P in L))
    if sec(zline) != 1: continue
    nsets += 1
    T_ = lambda Q1, R, M1: find_T(p, P0, next(P for P in L0 if P != P0), Q1, R, next(P for P in M1 if P != Q1), next(P for P in L2 if P != P0))
    zs = set()
    for Q1, R in itertools.permutations(pL1, 2):
        for M1 in tang[Q1]:
            TS = {apply(T_(Q1, R, M1), P, p) for P in S}
            tt = next(P[2] for P in TS if P[0] == 1 and P[1] == 0 and P[2] not in (0, 1))
            if tt != t: continue
            zs.add(tuple(sorted(P[2] for P in TS if P[0] == 1 and P[1] == 1)))
    check(Z in zs, 'synthetic: own normal form missing')
    K = o.key(p, t); Zmin = min(zs, key=lambda W: K[W]); groups3 += 1
    check(not o.d1o_drop(p, 27, t, Zmin), f'synthetic t={t} S={sorted(S)}: key-min Z {Zmin} dropped')
    check(not my_drop(p, t, Zmin, K, 1), 'synthetic (own rule)')
    for W in zs:
        if W != Zmin: nonmin3 += 1; dropped3 += my_drop(p, t, W, K, 1)
print(f'(4) synthetic p=13: {nsets} sets ({trials} tries), {groups3} groups, key-min kept in all; '
      f'{dropped3} of {nonmin3} non-min Z dropped', flush=True)
check(dropped3 > 0, 'non-vacuity (4)')
# ---------- (5) reproduction of dropped lists ----------
PIN = {(10, 33): ('e7a3a3d7cdbf9c91', 600, 'e7a3a3d7cdbf9c91', 600), (9, 30): ('aab58b1337d70681', 3800, 'bc6bd3a61f39af22', 3920),
       (8, 31): ('c678395e1ade3e88', 6200, 'f9bd13db21e6b019', 6320)}
for (k, s), (h1, n1, h2, n2) in PIN.items():
    a = run(str(k), str(s), '--dropped'); b = run(str(k), str(s), '--r11d', '--dropped')
    ha, hb = (hashlib.sha256(x.encode()).hexdigest()[:16] for x in (a, b))
    check((ha, len(a.split()), hb, len(b.split())) == (h1, n1, h2, n2), f'(5) {k}-{s}: dropped lists {ha} {len(a.split())} {hb} {len(b.split())}')
    rows = [l.split('\t') for l in subprocess.run([sys.executable, os.path.join(A, 'mkcaseq.py'), str(k), str(s)],
            capture_output=True, text=True, check=True).stdout.split('\n') if l.strip()]
    kept = sorted(set(range(len(rows))) - set(map(int, b.split())))
    check(run(str(k), str(s), '--r11d', '--idx').split() == d1.ranges(kept), f'(5) {k}-{s}: --idx is not the complement')
    dd1 = {int(r[0]) for r, x, y in d1.keep_rows(rows, s) if x}
    check(dd1 <= set(map(int, a.split())), f'(5) {k}-{s}: a D1-dropped row is D1o-kept')
    print(f'(5) {k}-{s}: {len(rows)} items, D1o drops {n1} (sha {ha}), D1o+R11d drops {n2} (sha {hb}), kept {len(kept)}; '
          f'D1 drops {len(dd1)} ⊆ D1o', flush=True)

print('ALL TESTS PASSED' if not fails else f'{fails} FAILURES'); sys.exit(1 if fails else 0)
