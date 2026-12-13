#!/usr/bin/env python3
"""Positive and negative controls of the gen640.py encoding (not part of the proof; shows the CNF is not vacuous).

For a known set S of PG(2,p) meeting every line in 1..C points (results/q7_cap4.txt, results/test_sets/*,
results/q11_cap4.txt = Klein's set, results/q13_cap5.txt = a (1..5)-set of PG(2,13), i.e. the cap relaxed to 5) and
random frames (a line l of PG(2,p) as the line at infinity, a point D of l outside S as the vertical direction, random
coordinates), A = S minus l is an affine set. All parameters of gen640.build are read off A exactly as Lemma 640red reads
them off the 6-27 configuration: column sizes (D1); slopes whose infinite point is in S: A-sizes 0..C-1 and the exact
multiset (D2); the other slopes: A-sizes 1..C (D3) with selectors over all vectors (D3/sel; no selectors if there are more than
20,000 vectors, i.e. for the cap-5 set); power sums k = 1..min(11, p-1) (D5); bounds on v4 of the points of A (D6); the
number of 4-lines of the slopes not through S (D7); the S-types (v2, v3, v4) of affine points in / not in A and the
weighted deficit sum (D8); the unit (x0, 0) after a translation (normalisation); a slope-2 cube (cfg = true vector).
The same build() code path as the 6-27 formulas is used.
Checks per frame (CaDiCaL, model checked here):
  (a) CNF + the 169 (p^2) point units of A: SAT (A is a model);
  (b) CNF alone: SAT, and the point set of the model has the read-off column sizes, line sizes and slope multisets
      (p < 13 only: for the (1..5)-set of PG(2,13) CaDiCaL found no model of the CNF alone within 600 s);
  (c) CNF + the units of A with one point of A moved to a non-point of the same column: UNSAT;
  (d) CNF with one multiset of (D2) perturbed (one count moved between two sizes) + the units of A: UNSAT.
usage: control640.py CADICAL [frames per set] [seed]"""
import itertools, os, random, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen640 as g

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'results')
SETS = [('q7_cap4.txt', 7, 4), ('test_sets/q7_cap4_k5_s16.txt', 7, 4), ('test_sets/q7_cap4_k5_s17.txt', 7, 4),
        ('test_sets/q7_cap4_k6_s19.txt', 7, 4), ('test_sets/q7_cap4_k6_s20.txt', 7, 4), ('q11_cap4.txt', 11, 4),
        ('q13_cap5.txt', 13, 5)]


def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x:
            i = pow(x, -1, p); return tuple(y * i % p for y in v)


def readset(f, p):
    S = set()
    for l in open(os.path.join(R, f)):
        l = l.strip()
        if l and not l.startswith('#'): S.add(norm(map(int, l.split()), p))
    return S


def det3(M, p):
    a = M
    return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0])) % p


def frame(S, p, C, rnd):
    pts = sorted({norm(v, p) for v in itertools.product(range(p), repeat=3) if any(v)})
    dot = lambda u, v: sum(x * y for x, y in zip(u, v)) % p
    while True:
        L = rnd.choice(pts)
        Ds = [P for P in pts if dot(L, P) == 0 and P not in S]
        if not Ds: continue
        D = rnd.choice(Ds)
        r1 = rnd.choice([v for v in pts if dot(v, D) == 0])
        r2 = rnd.choice(pts)
        M = [list(r1), list(r2), list(L)]
        if det3(M, p) and dot(r2, D): break
    img = lambda P: tuple(dot(r, P) for r in M)
    A, Sinf = set(), set()
    for P in S:
        x, y, z = img(P)
        if z: iz = pow(z, -1, p); A.add((x * iz % p, y * iz % p))
        else:
            assert x != 0 or y != 0
            Sinf.add(norm((x, y, 0), p))
    assert (0, 1, 0) not in Sinf
    return A, Sinf


def nvectors(sz, p, tot):
    w = [1] + [0] * tot
    for _ in range(p):
        w = [sum(w[t - n] for n in sz if t - n >= 0) for t in range(tot + 1)]
    return w[tot]


def params(A, Sinf, p, C):
    cols = [sum((x, y) in A for y in range(p)) for x in range(p)]
    shift = [int(norm((1, m, 0), p) in Sinf) for m in range(p)]
    ln = lambda m, c: sum((x, (m * x + c) % p) in A for x in range(p))
    sizes = [tuple(range(0, C)) if shift[m] else tuple(range(1, C + 1)) for m in range(p)]
    prof = [{n: sum(ln(m, c) == n for c in range(p)) for n in sizes[m]} if shift[m] else None for m in range(p)]
    N = len(A)
    nvec = nvectors(tuple(range(1, C + 1)), p, N)
    sel = [m for m in range(p) if not shift[m]]
    if nvec > 20000: sel = []                    # too many vectors (cap 5): no selectors
    colS = cols                                   # D outside S: column S-size = A-size
    def cnt(a, b, j):
        r = int(colS[a] == j)
        for m in range(p): r += (ln(m, (b - m * a) % p) + shift[m] == j)
        return r
    typ = {(a, b): (cnt(a, b, 2), cnt(a, b, 3), cnt(a, b, 4)) for a in range(p) for b in range(p)}
    v4in = [typ[P][2] for P in A]
    k4 = max(v4in)
    tin = sorted({typ[P] for P in A}); tout = sorted({typ[P] for P in typ if P not in A})
    wts = [k4 - t[2] for t in tin]; wtot = sum(k4 - v for v in v4in)
    t4 = sum(ln(m, c) == 4 for m in range(p) if not shift[m] for c in range(p))
    x0 = min(x for x in range(p) if cols[x] >= 1)
    return dict(p=p, cols=cols, sizes=sizes, prof=prof, sel=sel,
                ptv4=(min(v4in), max(v4in), shift, [int(c == 4) for c in colS]),
                t4sum=([m for m in range(p) if not shift[m]], t4),
                types=(tin, tout, shift, colS, wts, wtot)), x0, ln


def solve(cad, cnftext, extra):
    with tempfile.NamedTemporaryFile('w', suffix='.cnf', delete=False) as f:
        hdr, rest = cnftext.split('\n', 2)[1], cnftext.split('\n', 2)[2]
        _, _, nv, nc = hdr.split()
        f.write(f'p cnf {nv} {int(nc) + len(extra)}\n{rest}')
        for l in extra: f.write(f'{l} 0\n')
        fn = f.name
    out = subprocess.run(['timeout', '600', cad, '-q', fn], capture_output=True, text=True).stdout
    os.unlink(fn)
    st = 'SAT' if 's SATISFIABLE' in out else 'UNSAT' if 's UNSATISFIABLE' in out else 'UNKNOWN'
    model = set()
    for l in out.splitlines():
        if l.startswith('v'): model |= {int(t) for t in l.split()[1:] if int(t) > 0}
    return st, model


def main(a):
    cad = a[0]; nf = int(a[1]) if len(a) > 1 else 2; rnd = random.Random(int(a[2]) if len(a) > 2 else 1)
    ok = tot = 0
    for f, p, C in SETS:
        S = readset(f, p)
        for it in range(nf):
            A, Sinf = frame(S, p, C, rnd)
            kw, x0, ln = params(A, Sinf, p, C)
            b0 = min(y for y in range(p) if (x0, y) in A)
            A = {(x, (y - b0) % p) for x, y in A}                  # translation y -> y - b0: unit (x0, 0)
            kw, _, ln = params(A, Sinf, p, C)
            K = min(11, p - 1)
            m2 = [m for m in range(p) if kw['prof'][m] is None]
            cfg = {m2[0]: tuple(ln(m2[0], c) for c in range(p))} if m2 else None
            cnf = g.build(K=K, units=[(x0, 0)], cfg=cfg, **kw)
            txt = g.text(cnf, 'control')
            X = lambda x, y: x * p + y + 1
            units = [X(x, y) if (x, y) in A else -X(x, y) for x in range(p) for y in range(p)]
            ra, _ = solve(cad, txt, units)
            rb, mod = solve(cad, txt, []) if p < 13 else ('skipped', set())
            B = {(x, y) for x in range(p) for y in range(p) if X(x, y) in mod}
            bok = rb == 'SAT' and [sum((x, y) in B for y in range(p)) for x in range(p)] == kw['cols'] and all(
                sum((x, (m * x + c) % p) in B for x in range(p)) in kw['sizes'][m] for m in range(p) for c in range(p)) and all(
                kw['prof'][m] is None or all(sum(sum((x, (m * x + c) % p) in B for x in range(p)) == n for c in range(p)) == k
                                            for n, k in kw['prof'][m].items()) for m in range(p))
            P = rnd.choice(sorted(q for q in A if q != (x0, 0)))
            Q = rnd.choice([(P[0], y) for y in range(p) if (P[0], y) not in A])
            A2 = (A - {P}) | {Q}
            units2 = [X(x, y) if (x, y) in A2 else -X(x, y) for x in range(p) for y in range(p)]
            rc, _ = solve(cad, txt, units2)
            rd = 'n/a'
            ms = [m for m in range(p) if kw['prof'][m] and sum(v >= 1 for v in kw['prof'][m].values()) >= 2]
            if ms:
                kw2 = dict(kw); pr = [dict(x) if x else x for x in kw['prof']]
                n1, n2 = [n for n in sorted(pr[ms[0]]) if pr[ms[0]][n] >= 1][:2]
                pr[ms[0]][n1] -= 1; pr[ms[0]][n2] += 1
                kw2['prof'] = pr
                rd, _ = solve(cad, g.text(g.build(K=K, units=[(x0, 0)], cfg=cfg, **kw2), 'neg'), units)
            good = ra == 'SAT' and (bok or p == 13) and rc == 'UNSAT' and rd in ('UNSAT', 'n/a')
            tot += 1; ok += good
            print(f'CONTROL {f} p={p} C={C} frame {it}: |A|={len(A)} |S at inf|={len(Sinf)} sel={len(kw["sel"])} '
                  f'types_in={len(kw["types"][0])} types_out={len(kw["types"][1])} (a) {ra} (b) {rb} model-ok={bok} '
                  f'(c) {rc} (d) {rd} -> {"OK" if good else "FAIL"}', flush=True)
    print(f'CONTROLS {ok}/{tot} OK')
    return 0 if ok == tot else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
