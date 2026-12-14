#!/usr/bin/env python3
"""Algebraic-structure census of stored (1..C)-sets (prime witnesses p <= 103, q = 9, 27 char-3 sets).
For each set S: |S|, max load C, D0(S) = least degree of a curve containing S, the generic value
D0gen = least d with binom(d+2,2) > |S|, the Hilbert-function defect, and the best conic / cubic richness
found by random sampling (RANSAC: 5 or 9 random points of S, the unique curve through them, count of S on it).
Controls: a uniformly random set of the same size in the same plane.
Usage: python3 interp_census.py [seed]   (run from this directory; paths are relative to the repo layout)"""
import sys, os, re, glob, json, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ff import Plane, normalize
from linalg import hilbert, D0, evalmat, kernel_vector

R = '../../'          # notes/research/
WIT = [R + '2026-12-11_sweep_p41_151/witnesses/*.txt', R + '2026-12-13_wave52_asymmetric_witnesses/witnesses/*.txt',
       R + '2026-12-13_wave47_cap6_p59_target/witnesses/*.txt', R + '2026-12-13_wave50_cap6_71_73/witnesses/deepen/*.txt',
       R + '2026-12-13_wave49_p103_partial_hesse/out/witnesses/*.txt', R + '2026-12-12_wave27_r1_signed/witnesses/*.txt',
       R + '../../drafts/barriers_note/witnesses/*.txt']
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = random.Random(seed)
planes = {}
def plane(q):
    if q not in planes: planes[q] = Plane(q)
    return planes[q]

def read(fn, q):
    P = plane(q); S = []
    for line in open(fn):
        line = line.split('#')[0].strip()
        if not line: continue
        v = [int(t) % q for t in re.split(r'[ ,\t]+', line)[:3]]
        S.append(P.idx[normalize(P.F, v)])
    return sorted(set(S))

def richness(P, S, d, trials):
    F = P.F; pts = P.P[np.asarray(S)]; E = evalmat(F, pts, d); m = E.shape[1] - 1
    best = 0
    for _ in range(trials):
        sub = rng.sample(range(len(S)), m)
        v = kernel_vector(F, E[sub])
        if v is None: continue
        val = np.zeros(len(S), dtype=np.int64)
        for k in range(len(v)):
            if v[k]: val = F.add[val, F.mul[v[k], E[:, k]]]
        best = max(best, int(np.count_nonzero(val == 0)))
    return best

def d0gen(n):
    d = 1
    while (d + 1) * (d + 2) // 2 <= n: d += 1
    return d

def row(name, q, S, trials=(3000, 3000)):
    P = plane(q); L = P.loads(S); pts = P.P[np.asarray(S)]
    d0 = D0(P.F, pts); hf = hilbert(P.F, pts, d0)
    defect = [(d, g - r) for d, r, g in hf if g - r > 0]
    r2 = richness(P, S, 2, trials[0]); r3 = richness(P, S, 3, trials[1])
    Rn = sorted(rng.sample(range(P.N), len(S))); ptsR = P.P[np.asarray(Rn)]
    d0R = D0(P.F, ptsR); r2R = richness(P, Rn, 2, trials[0]); r3R = richness(P, Rn, 3, trials[1])
    return '%-34s q=%-4d C=%d min=%d |S|=%-4d D0=%-3d gen=%-3d defect=%s conic=%d cubic=%d | random: D0=%d conic=%d cubic=%d' % (
        name, q, L.max(), L.min(), len(S), d0, d0gen(len(S)), defect, r2, r3, d0R, r2R, r3R)

if __name__ == '__main__':
    files = []
    for g in WIT: files += sorted(glob.glob(g))
    # char-3 sets
    for q, f in [(9, 'sets_q9.json'), (27, 'sets_q27.json')]:
        sets = json.load(open(R + '2026-12-10_wave19_charfilter_proofmining/W19-charfilter/' + f))
        for k, S in enumerate(sets[:6]):
            print(row('W19_%s[%d]' % (f, k), q, sorted(S)), flush=True)
    # the two-graph set S2G = {y = x^3} u {y = -x^3} u {(0:1:0)} at q = 9, 27
    for q in (9, 27):
        P = plane(q); F = P.F; S = set()
        for x in range(q):
            c = int(F.pw[x, 3]); S.add(P.idx[(x, c, 1)]); S.add(P.idx[(x, int(F.neg[c]), 1)])
        S.add(P.idx[(0, 1, 0)])
        print(row('S2G(two cubics)', q, sorted(S)), flush=True)
    for fn in files:
        m = re.search(r'(?:^|_|/)(?:p|q|PG2_)(\d+)', os.path.basename(fn)) or re.search(r'(?:p|q)(\d+)', os.path.basename(fn))
        q = int(m.group(1))
        if q > 103: continue
        try: S = read(fn, q)
        except Exception as e: print('skip', fn, e); continue
        print(row(os.path.basename(fn), q, S), flush=True)
