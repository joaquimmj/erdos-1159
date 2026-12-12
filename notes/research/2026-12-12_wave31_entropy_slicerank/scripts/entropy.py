"""Entropy statistics of (1..C)-sets (memo section 1).

For each set S in PG(2,q):
  * pencil deficits: Delta_O = log(q+1) - H(line OX), X uniform on S minus O, over all points O
    (Lemma E1 bound: Delta_O <= log(C (q+1)/|S - O|) for O not in S);
  * secant-line min-entropy deficit: 2 log q - H_inf(line XY), X != Y uniform in S (Lemma E1;
    the printed reference column is 2 log C, looser than the proved bound log(C(C-1)));
  * entropic Ruzsa self-distance d(S) = H(X - X') - H(X), X, X' iid uniform on S_aff,
    over every affine chart (every choice of line at infinity), plus the doubling |S_aff - S_aff|/|S_aff|.
Random subsets of the same size are the control.  Natural logs throughout.
Usage: python3 entropy.py [maxcharts]
"""
import sys, math, random
import numpy as np
from sets import load, plane, NAMES

def H(counts):
    c = np.asarray([x for x in counts if x > 0], dtype=float)
    p = c / c.sum()
    return float(-(p * np.log(p)).sum())

def pencil_deficits(P, S):
    q = P.q; Sset = set(S); out_in, out_out = [], []
    for O in range(P.N):
        cnt = [sum(1 for i in P.lines[j] if i in Sset and i != O) for j in P.pt_lines[O]]
        d = math.log(q + 1) - H(cnt)
        (out_in if O in Sset else out_out).append(d)
    return max(out_out), max(out_in) if out_in else float('nan')

def secant_deficit(P, S):
    ld = P.loads(S); s = len(S)
    pmax = max(k * (k - 1) for k in ld) / (s * (s - 1))
    return 2 * math.log(P.q) + math.log(pmax)   # 2 log q - H_inf

def charts(P, maxcharts, rng):
    F = P.F; q = P.q
    lines = list(range(P.N))
    if len(lines) > maxcharts:
        lines = rng.sample(lines, maxcharts)
    for j in lines:
        u = P.pts[j]                       # dual coordinates of the line at infinity
        # complete u to a basis with two standard forms
        forms = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
        for a in range(3):
            for b in range(a + 1, 3):
                M = [forms[a], forms[b], u]
                if det3(F, M) != 0:
                    yield j, M
                    break
            else:
                continue
            break

def det3(F, M):
    m, a = F.mul, F.add
    def t(x, y, z): return m[m[x][y]][z]
    pos = a[a[t(M[0][0], M[1][1], M[2][2])][t(M[0][1], M[1][2], M[2][0])]][t(M[0][2], M[1][0], M[2][1])]
    neg = a[a[t(M[0][2], M[1][1], M[2][0])][t(M[0][0], M[1][2], M[2][1])]][t(M[0][1], M[1][0], M[2][2])]
    return F.sub(pos, neg)

def ev(F, f, X):
    return F.add[F.add[F.mul[f[0]][X[0]]][F.mul[f[1]][X[1]]]][F.mul[f[2]][X[2]]]

def ruzsa(P, S, maxcharts, rng):
    F = P.F; q = P.q
    SUB = np.array([[F.sub(a, b) for b in range(q)] for a in range(q)], dtype=np.int64)
    res = []
    for j, M in charts(P, maxcharts, rng):
        xs, ys = [], []
        for i in S:
            X = P.pts[i]
            w = ev(F, M[2], X)
            if w == 0:
                continue
            iw = F.inv[w]
            xs.append(F.mul[ev(F, M[0], X)][iw]); ys.append(F.mul[ev(F, M[1], X)][iw])
        xs = np.array(xs); ys = np.array(ys); n = len(xs)
        dx = SUB[xs[:, None], xs[None, :]]; dy = SUB[ys[:, None], ys[None, :]]
        code = (dx * q + dy).ravel()
        cnt = np.bincount(code, minlength=q * q)
        d = H(cnt) - math.log(n)
        res.append((d, np.count_nonzero(cnt) / n, n))
    return res

def main():
    maxcharts = int(sys.argv[1]) if len(sys.argv) > 1 else 400
    rng = random.Random(1)
    print('# name q s C | pencil max Delta (O not in S, O in S) logC-bound | secant Hinf deficit 2logC |'
          ' Ruzsa d: min med max | doubling min | random-control d: min med | rand doubling min')
    for name in NAMES:
        q, S, lo, C = load(name); P = plane(q); s = len(S)
        po, pi = pencil_deficits(P, S)
        bound = math.log(C * (q + 1) / s)
        sd = secant_deficit(P, S)
        r = ruzsa(P, S, maxcharts, rng)
        ds = sorted(x[0] for x in r); dbl = min(x[1] for x in r)
        rr = []
        for t in range(2):
            R = rng.sample(range(P.N), s)
            rr += ruzsa(P, R, maxcharts // 2, rng)
        rds = sorted(x[0] for x in rr); rdbl = min(x[1] for x in rr)
        print(f'{name:12s} q={q:3d} s={s:4d} C={C} | {po:.3f} {pi:.3f} {bound:.3f} | {sd:.3f} {2*math.log(C):.3f} |'
              f' {ds[0]:.3f} {ds[len(ds)//2]:.3f} {ds[-1]:.3f} | {dbl:.2f} | {rds[0]:.3f} {rds[len(rds)//2]:.3f} | {rdbl:.2f}  (log q={math.log(q):.3f}, charts={len(ds)})',
              flush=True)

if __name__ == '__main__':
    main()
