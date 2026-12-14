"""Small-p audit of cubic_gap.md on the stored (1..4)-sets.

For every stored cap-4 set S (p = 7, 11) find EVERY plane cubic containing
>= 9 points of S (via 9-point interpolation, not only Weierstrass models in a
fixed frame), keep the absolutely irreducible ones, and compare:
  * G  = #{lines with 3 distinct smooth rational points of X, S-load 1, the S point off X}
    with the leading term p^2/18 (1-alpha)(2-3alpha) of cubic_gap (2);
  * the cross-pair deviation  sum_L k r - a|R|/2  (cubic_gap (3));
  * the moment values [k],[k(k-1)],[r],[kr] against 3a,6a^2,2-a,3a(2-a);
  * the trace statistic of cubic_gap §6 for full (h <= 12) cubics.
Usage: python3 small_audit.py > ../out/small_audit.txt
"""
import itertools, json, sys
from pathlib import Path
import numpy as np
import pg

ROOT = Path('/home/user/erdos-1159')
MONO = [(3,0,0),(2,1,0),(2,0,1),(1,2,0),(1,1,1),(1,0,2),(0,3,0),(0,2,1),(0,1,2),(0,0,3)]


def mono_row(P, p):
    x, y, z = P
    return [pow(x,a,p)*pow(y,b,p)*pow(z,c,p) % p for a,b,c in MONO]


def nullspace_mod(M, p):
    M = [r[:] for r in M]
    rows, cols = len(M), len(M[0])
    piv = []
    r = 0
    for c in range(cols):
        pr = next((i for i in range(r, rows) if M[i][c] % p), None)
        if pr is None:
            continue
        M[r], M[pr] = M[pr], M[r]
        inv = pow(M[r][c], -1, p)
        M[r] = [v*inv % p for v in M[r]]
        for i in range(rows):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(a - f*b) % p for a, b in zip(M[i], M[r])]
        piv.append(c)
        r += 1
        if r == rows:
            break
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for f in free:
        v = [0]*cols
        v[f] = 1
        for i, c in enumerate(piv):
            v[c] = (-M[i][f]) % p
        basis.append(v)
    return basis


def normalise(v, p):
    i = next(j for j in range(len(v)) if v[j] % p)
    inv = pow(v[i], -1, p)
    return tuple(t*inv % p for t in v)


def evalF(F, P, p):
    return sum(c*m for c, m in zip(F, mono_row(P, p))) % p


def grad(F, P, p):
    x, y, z = P
    g = [0, 0, 0]
    for c, (a, b, e) in zip(F, MONO):
        if c == 0:
            continue
        if a: g[0] += c*a*pow(x,a-1,p)*pow(y,b,p)*pow(z,e,p)
        if b: g[1] += c*b*pow(x,a,p)*pow(y,b-1,p)*pow(z,e,p)
        if e: g[2] += c*e*pow(x,a,p)*pow(y,b,p)*pow(z,e-1,p)
    return tuple(t % p for t in g)


def analyse(p, S, label, out):
    pts, Lin = pg.incidence(p)
    P = [tuple(map(int, v)) for v in pts]
    Sidx = sorted(pg.index(v, p) for v in S)
    Sset = set(Sidx)
    lineS = [len(Sset.intersection(Lin[l])) for l in range(len(P))]
    assert all(1 <= y <= 4 for y in lineS), label
    s = len(Sidx)
    D = sum(1 for y in lineS if y in (2, 3))
    rows = {i: mono_row(P[i], p) for i in Sidx}
    cubics = set()
    for sub in itertools.combinations(Sidx, 9):
        ns = nullspace_mod([rows[i] for i in sub], p)
        if len(ns) == 1:
            cubics.add(normalise(ns[0], p))
    out.write(f"\n== {label}: p={p} s={s} D={D}; cubics through >=9 S-points (unique interpolants): {len(cubics)}\n")
    res = []
    for F in cubics:
        on = [i for i in range(len(P)) if evalF(F, P[i], p) == 0]
        onset = set(on)
        # absolute irreducibility: >=9 rational points and no rational line inside
        if any(onset.issuperset(Lin[l]) for l in range(len(P))):
            continue
        sing = [i for i in on if grad(F, P[i], p) == (0, 0, 0)]
        X = [i for i in on if i not in sing]
        Xs = set(X)
        N = len(X)
        A = Xs & Sset
        a = len(A)
        R = Sset - Xs
        h = N - a
        rows_L = []
        for l in range(len(P)):
            pl = set(Lin[l].tolist())
            if len(pl & Xs) == 3:
                rows_L.append((len(pl & A), len(pl & R), l))
        nL = len(rows_L)
        G = sum(1 for k, r, l in rows_L if k == 0 and r == 1)
        alpha = a / p
        pred = p*p/18*(1-alpha)*(2-3*alpha)
        alphaN = a / N
        predN = nL/3*(1-alphaN)*(2-3*alphaN)
        kr = sum(k*r for k, r, l in rows_L)
        dev = kr - a*len(R)/2
        mk = sum(k for k, r, l in rows_L)/nL
        mkk = sum(k*(k-1) for k, r, l in rows_L)/nL
        mr = sum(r for k, r, l in rows_L)/nL
        mkr = kr/nL
        typ = 'smooth' if not sing else 'singular'
        res.append(dict(a=a, F=F, typ=typ, N=N, h=h, G=G, pred=pred, predN=predN, nL=nL, kr=kr,
                        akr=a*len(R)/2, mk=mk, mkk=mkk, mr=mr, mkr=mkr, alpha=alpha, sing=sing, X=Xs, R=R))
    if not res:
        return
    amax = max(r['a'] for r in res)
    from collections import Counter
    out.write(f"  a-distribution (smooth-locus points of S on abs. irreducible cubics with >=9 S points): "
              f"{sorted(Counter(r['a'] for r in res).items())}\n")
    out.write(f"  h-distribution: {sorted(Counter(r['h'] for r in res).items())}\n")
    neg = [r for r in res if r['pred'] < 0]
    out.write(f"  cubics with negative leading term p^2/18(1-a)(2-3a): {len(neg)}; their G values: "
              f"{sorted(Counter(r['G'] for r in neg).items())}\n")
    devs = [r['kr'] - r['akr'] for r in res]
    out.write(f"  cross-pair deviation sum_L kr - a|R|/2: min {min(devs):.1f}, max {max(devs):.1f}; p^1.75={p**1.75:.1f}\n")
    for r in sorted(res, key=lambda r: (-r['a'], r['h']))[:4]:
        out.write(f"  top cubic {r['F']} [{r['typ']}, N={r['N']}] a={r['a']} h={r['h']} |L|={r['nL']} G={r['G']}"
                  f" pred={r['pred']:.2f} pred(|L|,a/N)={r['predN']:.2f} kr={r['kr']} vs {r['akr']:.1f}\n")
        out.write(f"     [k]={r['mk']:.3f} vs 3a={3*r['alpha']:.3f}; [k(k-1)]={r['mkk']:.3f} vs 6a^2={6*r['alpha']**2:.3f};"
                  f" [r]={r['mr']:.3f} vs 2-a={2-r['alpha']:.3f}; [kr]={r['mkr']:.3f} vs 3a(2-a)={3*r['alpha']*(2-r['alpha']):.3f}\n")
        if r['h'] <= 12 and r['typ'] == 'smooth':
            trace_check(p, r['F'], P, Lin, r['X'], r['sing'], Sset, r['R'], out)
    out.write(f"  absolutely irreducible cubics with >=9 S-points: {len(res)}\n")


def trace_check(p, F, P, Lin, Xs, sing, Sset, R, out):
    """cubic_gap §6: for P in R, b_P = -sum over pencil of chi(Delta_P); compare with rho-p-2."""
    on_all = Xs | set(sing)
    rho = len(R)
    tang = set()
    for q in Xs:
        g = grad(F, P[q], p)
        tang.add(pg.index(g, p))
    vals = []
    for c in sorted(R):
        lines = [l for l in range(len(P)) if c in set(Lin[l].tolist())]
        tot = 0
        for l in lines:
            if l in tang:
                continue
            i = len(on_all.intersection(Lin[l].tolist()))
            if any(sv in Lin[l] for sv in sing):
                continue
            tot += {0: 1, 3: 1, 1: -1}[i]
        b = -tot
        vals.append(b)
    target = rho - p - 2
    out.write(f"     §6 traces: rho={rho}, rho-p-2={target}, b_P over R: {sorted(vals)};"
              f" sum|b_P-target|={sum(abs(b-target) for b in vals)} (p={p}, Weil range |b|<=4sqrt p={4*p**0.5:.1f})\n")


def read_txt(path):
    return [tuple(map(int, l.split())) for l in Path(path).read_text().splitlines() if l.strip() and not l.startswith('#')]


if __name__ == '__main__':
    out = sys.stdout
    sets = []
    sets.append((7, read_txt(ROOT/'results/q7_cap4.txt'), 'results/q7_cap4.txt'))
    for f in sorted((ROOT/'results/test_sets').glob('q7_cap4_*.txt')):
        sets.append((7, read_txt(f), str(f.relative_to(ROOT))))
    sets.append((11, read_txt(ROOT/'results/q11_cap4.txt'), 'results/q11_cap4.txt'))
    w = json.loads((ROOT/'notes/research/2026-12-10_wave3_elliptic/W3-elliptic/w_p11_C4_1_0.json').read_text())
    pts = pg.all_points(11)
    sets.append((11, [tuple(map(int, pts[i])) for i in w['S']], 'W3 witness w_p11_C4_1_0.json'))
    for p, S, lab in sets:
        analyse(p, S, lab, out)
