"""Heavy-pencil census.  For each verified (1..C)-set: h_t(V) for all V by checkers A and B (must agree),
summary statistics, and random controls R1 (uniform |S|-set) and R2 (random blocking set of size ~|S|).

usage: python3 census.py MANIFEST OUT_JSONL [pmin pmax ncontrol]
"""
import sys, json, time
import numpy as np
from pg import Field, Plane, checker_A, checker_B, loads_A
from collect import parse

ROOT = '../../../..'


def stats(H, inS, C, ld=None):
    h4 = H[4]; hc = H[max(3, C - 1)]
    out = dict(min_h4=int(h4.min()), min_h4_out=int(h4[~inS].min()), min_h4_in=int(h4[inS].min()),
               mean_h4=float(h4.mean()), min_hC1=int(hc.min()), min_h3=int(H[3].min()),
               argmin_h4=int(h4.argmin()), argmin_in=bool(inS[h4.argmin()]),
               n_h4_le3=int((h4 <= 3).sum()))
    return out


def random_blocking(PL, s, rng, lines_pts_cache):
    """uniform s0-set, then repeatedly a uniform point on a uniform uncovered line; s0 tuned to hit ~s."""
    s0 = max(1, int(0.8 * s))
    for attempt in range(4):
        S = set(rng.choice(PL.N, size=s0, replace=False).tolist())
        ld = loads_A(PL, np.array(sorted(S)))
        unc = set(np.where(ld == 0)[0].tolist())
        while unc:
            L = rng.choice(sorted(unc))
            pts = lines_pts_cache(L)
            P = int(rng.choice(pts))
            S.add(P)
            # remove all lines through P from unc: lines through P = points of the dual line P
            for M in lines_pts_cache(P):
                unc.discard(int(M))
        if abs(len(S) - s) <= max(2, s // 50) or attempt == 3:
            return np.array(sorted(S))
        s0 = max(1, s0 - (len(S) - s))
    return np.array(sorted(S))


def run(PL, S, C, label, rng, ncontrol, verify_B=True):
    t0 = time.time()
    ld, HA = checker_A(PL, S, 9)
    assert ld.min() >= 1 and ld.max() == C, (ld.min(), ld.max(), C)
    inS = np.zeros(PL.N, bool); inS[S] = True
    rec = dict(label=label, q=PL.q, C=C, s=int(len(S)))
    rec.update(stats(HA, inS, C))
    if verify_B:
        HB, bl, mx = checker_B(PL, S, 9)
        rec['B_agree'] = bool(all((HA[t] == HB[t]).all() for t in HA)) and bl and mx == C
    from pg import line_points
    cache = {}
    def lp(L):
        if L not in cache:
            cache[L] = line_points(PL, PL.pts[[L]])[0]
        return cache[L]
    for name in ('R1', 'R2'):
        vals = []; valsC = []
        import os
        nrep = ncontrol if name == 'R1' else int(os.environ.get('NR2', ncontrol))
        for _ in range(nrep):
            if name == 'R1':
                T = np.sort(rng.choice(PL.N, size=len(S), replace=False))
            else:
                T = random_blocking(PL, len(S), rng, lp)
            ldT, HT = checker_A(PL, T, 9)
            vals.append(int(HT[4].min())); valsC.append(int(ldT.max()))
        rec[name + '_min_h4'] = vals if vals else [-1]; rec[name + '_maxload'] = valsC
    rec['sec'] = round(time.time() - t0, 1)
    return rec


def main():
    man = json.load(open(sys.argv[1]))
    out = open(sys.argv[2], 'a')
    pmin = int(sys.argv[3]); pmax = int(sys.argv[4]); nc = int(sys.argv[5])
    Cs = (5, 6, 7, 8)
    rng = np.random.default_rng(50)
    planes = {}
    for row in sorted(man, key=lambda r: (r['p'], r['C'], r['s'])):
        p, C = row['p'], row['C']
        if not (pmin <= p <= pmax) or C not in Cs:
            continue
        if p not in planes:
            planes = {p: Plane(Field(p))}
        PL = planes[p]
        _, pts = parse(ROOT + '/' + row['path'])
        S = np.unique(PL.canon(np.array(pts, dtype=np.int64)))
        rec = run(PL, S, C, row['path'], rng, nc)
        out.write(json.dumps(rec) + '\n'); out.flush()
        print(p, C, rec['s'], 'min_h4', rec['min_h4'], 'out', rec['min_h4_out'], 'in', rec['min_h4_in'],
              'R1', rec['R1_min_h4'], 'R2', rec['R2_min_h4'], 'B', rec.get('B_agree'), rec['sec'], flush=True)


if __name__ == '__main__':
    main()
