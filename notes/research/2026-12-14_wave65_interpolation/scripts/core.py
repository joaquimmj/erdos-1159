"""Common tools: PG(2,p) for a prime p, stored point sets, line loads, pencil counts.
Points and lines are normalised triples (first non-zero coordinate 1 from the right: (x,y,1), (x,1,0), (1,0,0))."""
import os, re, glob, json
import numpy as np

REPO = '/home/user/erdos-1159'

def all_points(p):
    a = np.arange(p)
    X, Y = np.meshgrid(a, a, indexing='ij')
    aff = np.stack([X.ravel(), Y.ravel(), np.ones(p * p, dtype=np.int64)], 1)
    inf = np.stack([a, np.ones(p, dtype=np.int64), np.zeros(p, dtype=np.int64)], 1)
    return np.concatenate([aff, inf, np.array([[1, 0, 0]])]).astype(np.int64)

def normalise(P, p):
    P = np.array(P, dtype=np.int64) % p
    out = []
    for v in P:
        v = [int(c) for c in v]
        k = max(i for i in range(3) if v[i])
        inv = pow(v[k], p - 2, p)
        out.append(tuple(c * inv % p for c in v))
    return sorted(set(out))

def loads(p, S, lines=None, chunk=4000):
    """load of every line (rows of `lines`, default all lines) with respect to the point list S"""
    if lines is None:
        lines = all_points(p)
    S = np.array(S, dtype=np.int64)
    out = np.zeros(len(lines), dtype=np.int64)
    for i in range(0, len(lines), chunk):
        out[i:i + chunk] = ((lines[i:i + chunk] @ S.T) % p == 0).sum(1)
    return out

def pencil_counts(p, pts, lines, cls, ncls, chunk=2000):
    """a[P, i] = number of lines through P whose class cls[line] equals i"""
    pts = np.array(pts, dtype=np.int64)
    out = np.zeros((len(pts), ncls), dtype=np.int64)
    onehot = np.zeros((len(lines), ncls), dtype=np.int64)
    onehot[np.arange(len(lines)), cls] = 1
    for i in range(0, len(pts), chunk):
        inc = ((pts[i:i + chunk] @ lines.T) % p == 0).astype(np.int64)
        out[i:i + chunk] = inc @ onehot
    return out

def read_set(path):
    pts = []
    for line in open(path):
        line = line.split('#')[0].split()
        if len(line) == 3:
            pts.append(tuple(int(c) for c in line))
    return pts

def guess_p(path):
    name = os.path.basename(path)
    head = open(path).readline()
    for pat, txt in ((r'PG\(2,\s*(\d+)\)', head), (r'[pq](\d+)', name), (r'PG2_(\d+)', name), (r't_(\d+)_', name)):
        m = re.search(pat, txt)
        if m:
            return int(m.group(1))
    raise ValueError(path)

def stored_sets(maxp=10 ** 9):
    """(label, p, S) for the stored prime sets named in the task"""
    pats = ['results/q7_cap4.txt', 'results/q11_cap4.txt', 'results/q13_cap5.txt', 'results/q17_cap5.txt',
            'results/q19_cap5.txt', 'results/test_sets/*.txt',
            'notes/research/2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/*.txt',
            'notes/research/2026-12-10_wave4_upper_sweep/W4-upper-sweep/final/*.txt',
            'notes/research/2026-12-11_sweep_p41_151/witnesses/*.txt',
            'notes/research/2026-12-13_wave49_p103_partial_hesse/out/witnesses/*.txt',
            'notes/research/2026-12-13_wave47_loweredge_decay/data/wit_*.txt',
            'notes/research/2026-12-12_wave32_program_search/data/wit_*.txt']
    out = []
    for pat in pats:
        for f in sorted(glob.glob(os.path.join(REPO, pat))):
            try:
                p = guess_p(f)
            except ValueError:
                continue
            if p > maxp:
                continue
            S = normalise(read_set(f), p)
            if S:
                out.append((os.path.relpath(f, REPO), p, S))
    return out

def review_sets():
    """the 836 (1..4)-sets of wave 64 (q = 5, 7, 11 only: prime orders), as index lists into that wave's plane"""
    return json.load(open(os.path.join(REPO, 'notes/research/2026-12-14_wave64_review_central/out/sets.json')))

def isqrt(n):
    import math
    return math.isqrt(int(n))
