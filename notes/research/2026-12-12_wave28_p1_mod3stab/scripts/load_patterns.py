"""Residue patterns of line loads and the Redei-discriminant ratio on verified witnesses.

For each witness S in PG(2,p) (p prime, triple format) we compute:
  C      max load (checked: min load >= 1, i.e. S is blocking)
  off    #{lines with load not in {1, C}}          (the "defect" lines for cap C)
  QC     sum_L (y_L - 1)(C - y_L)  (= standard-equation quantity, depends on s only)
  ex_r   min over residues c of #{lines with load != c mod r}, r = 2..7
  ex2_r  min over pairs {c,c'} of #{lines with load not in {c,c'} mod r}, r = 3..7
  phi_r  sum_L ((y_L - 1) mod r) / sum_L (y_L - 1)  (r-th power defect of Redei fibres)
  rho    Redei discriminant ratio sum_{L not through P0} (y_L - 2)_+ / (d(d-1)),
         d = s - p - 1, min and max over P0 in S lying on a tangent line
  checkW identity q*x_P = sum_{L through P} y_L - s at every point (sanity)
The same quantities for a uniformly random set of the same size are printed as a baseline.
Usage: python3 load_patterns.py FILE...   (output: one TSV row per file)
The random generator is reseeded per file from the file's base name, so a row does not
depend on which other files are in the input list.
"""
import os
import re
import sys
import zlib
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plane import read_points, loads, dedup, lines_through


def isprime(n):
    return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))


def guess_p(path, pts):
    m = re.search(r'(?:PG2_|PG\(2,|/p|^p|q)(\d+)', path.split('/')[-1]) or re.search(r'p(\d+)_', path)
    if m:
        return int(m.group(1))
    m = re.search(r'/q(\d+)_', path)
    if m:
        return int(m.group(1))
    with open(path) as fh:
        head = fh.readline()
    m = re.search(r'PG\(2,(\d+)\)|p=(\d+)', head)
    if m:
        return int(m.group(1) or m.group(2))
    return None


def stats(y, s, p, inc=None, pts=None):
    N = len(y)
    C = int(y.max())
    out = {}
    out['C'] = C
    out['min'] = int(y.min())
    out['off'] = int(np.sum((y != 1) & (y != C)))
    out['QC'] = int(np.sum((y - 1) * (C - y)))
    for r in range(2, 8):
        cnt = np.bincount(y % r, minlength=r)
        out['ex%d' % r] = int(N - cnt.max())
        if r >= 3:
            best = max(cnt[a] + cnt[b] for a in range(r) for b in range(a + 1, r))
            out['exx%d' % r] = int(N - best)
    tot = np.sum(y - 1)
    for r in (2, 3, 4, 5):
        out['phi%d' % r] = float(np.sum((y - 1) % r) / tot)
    d = s - p - 1
    if inc is not None and d >= 2:
        T = np.sum(np.clip(y - 2, 0, None))
        rhos = []
        for li in inc:
            if np.any(y[li] == 1):
                rhos.append((T - np.sum(np.clip(y[li] - 2, 0, None))) / (d * (d - 1)))
        out['rho_min'] = float(min(rhos)) if rhos else float('nan')
        out['rho_max'] = float(max(rhos)) if rhos else float('nan')
    else:
        out['rho_min'] = out['rho_max'] = float('nan')
    return out


def check_identity(y, inc, s, p, rng):
    # q x_P = sum_{L through P} y_L - s, tested on all points of S and 200 random points
    for li in inc:
        if int(np.sum(y[li])) - s != p:
            return False
    for _ in range(200):
        pt = tuple(int(v) for v in rng.integers(0, p, 3))
        if pt == (0, 0, 0):
            continue
        li = lines_through(pt, p)
        v = int(np.sum(y[li])) - s
        if v not in (0, p):
            return False
    return True


def main(files):
    cols = ['file', 'p', 's', 'C', 'min', 'off', 'off/p', 'QC/p2', 'ex2/p', 'ex3/p', 'ex4/p', 'ex5/p',
            'exx3/p', 'exx4/p', 'exx5/p', 'phi2', 'phi3', 'phi4', 'phi5', 'rho_min', 'rho_max',
            'rand_ex3/p', 'rand_phi3', 'rand_rho', 'checkW']
    print('\t'.join(cols))
    for f in files:
        rng = np.random.default_rng(zlib.crc32(f.split('/')[-1].encode()))
        pts = read_points(f)
        if not pts:
            continue
        p = guess_p(f, pts)
        if p is None or not isprime(p) or p < 5:
            continue
        pts = dedup(pts, p)
        s = len(pts)
        y, inc = loads(pts, p)
        st = stats(y, s, p, inc)
        ok = check_identity(y, inc, s, p, rng)
        # random baseline of the same size
        N = p * p + p + 1
        from plane import index_to_triple
        ridx = rng.choice(N, size=s, replace=False)
        rpts = [index_to_triple(int(i), p) for i in ridx]
        ry, rinc = loads(rpts, p)
        rst = stats(ry, s, p, rinc if p <= 200 else None)
        name = f.split('/')[-1]
        row = [name, p, s, st['C'], st['min'], st['off'], st['off'] / p, st['QC'] / p ** 2,
               st['ex2'] / p, st['ex3'] / p, st['ex4'] / p, st['ex5'] / p,
               st['exx3'] / p, st['exx4'] / p, st['exx5'] / p,
               st['phi2'], st['phi3'], st['phi4'], st['phi5'], st['rho_min'], st['rho_max'],
               rst['ex3'] / p, rst['phi3'], rst['rho_min'], ok]
        print('\t'.join(('%.3f' % v) if isinstance(v, float) else str(v) for v in row), flush=True)


if __name__ == '__main__':
    main(sys.argv[1:])
