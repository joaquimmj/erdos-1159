"""Characteristic 3: the mod-3 defect vector v_L = (1 - x_L) mod 3 of a (1..4)-set is a codeword of the
ternary code of (dual) lines of weight F; test the 'few pencils' structure on S_A(9, 27, 81), the q = 9
Baer subplane and unital, and annealed (1..4)-sets of PG(2,9) (and PG(2,27) if found quickly).

Usage: nice -n 19 python3 char3_codeword.py  -> ../data/char3_codeword.json
"""
import json, sys, time
from pathlib import Path
import numpy as np
import pg, sets, defect

OUT = Path(__file__).resolve().parent.parent / 'data'


def analyse(P, S, name):
    b = defect.basic(P, S)
    q = P.q
    rec = dict(name=name, q=q, s=b['s'], u=b['u'], t=b['t'], F=b['F'], cap=b['cap'], minload=b['minload'])
    if not (b['minload'] >= 1 and b['cap'] <= 4):
        rec['skip'] = 'not a (1..4)-set'
        return rec
    v, sums = defect.mod3_vector(P, b['x'])
    rec['weight_v'] = int((v != 0).sum())
    rec['line_sums_mod3'] = sorted(set(sums.tolist()))          # constant <=> codeword (q = 0 mod 3)
    comb = defect.pencil_combination(P, v, b['d'])
    rec['pencils'] = None if comb is None else [
        dict(pt=P.pts[c], lam=l, inS=bool(b['inS'][c]), d=int(b['d'][c]),
             loads_on_pencil=sorted(set(b['x'][P.ptlines[c]].tolist()))) for c, l in comb]
    d = b['d']; e = b['e']
    if comb is not None:
        cs = [c for c, _ in comb]
        rec['centres_collinear'] = defect.collinear(P, cs)
        side = np.zeros(P.N, dtype=bool)
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                side |= P.inc[(P.inc[:, cs[i]] & P.inc[:, cs[j]])].any(0)
        for c in cs: side[c] = True
        off = ~side
        rec['d_off_sides'] = sorted(set(d[off].tolist()))
        rec['e_off_sides'] = sorted(set(e[off].tolist()))
        # 1 mod 3 multiset: S + sum lam_j C_j
        mult = b['inS'].astype(int)
        for c, l in comb: mult[c] += l
        ld = (P.inc.astype(np.int16) @ mult.astype(np.int16)) if P.N <= 1000 else \
            np.array([mult[P.lines[L]].sum() for L in range(P.N)])
        rec['multiset_loads_mod3'] = sorted(set((ld % 3).tolist()))
    T = b['s'] - q - 1; r = (-T) % 3
    out = ~b['inS']
    rec['r'] = r
    rec['min_e_out'] = int(e[out].min())
    rec['k'] = (int(e[out].min()) - r) // 3
    kq = np.nonzero(out & (e == r))[0]
    rec['n_k0_points'] = int(len(kq))
    if comb is not None:
        rec['k0_points_on_sides'] = int(side[kq].sum())
    vals, cnt = np.unique(d, return_counts=True)
    rec['d_hist'] = {int(a): int(c) for a, c in zip(vals, cnt)}
    rec['d_mean'] = float(d.mean()); rec['d_var'] = float(d.var())
    return rec


def main():
    t0 = time.time()
    res = []
    P9 = pg.PG2(9)
    res.append(analyse(P9, sets.S_A(P9), 'S_A(9)'))
    res.append(analyse(P9, sets.baer(P9), 'Baer(9)'))
    res.append(analyse(P9, sets.unital(P9), 'unital(9)'))
    found = {}
    for size in range(16, 26):
        for seed in range(4):
            S = sets.anneal(P9, 4, size, seed=seed, steps=600000)
            if S is not None:
                key = tuple(sorted(defect.basic(P9, S)['t'].items()))
                found.setdefault(size, set())
                if key in found[size] and len(found[size]) >= 3:
                    continue
                found[size].add(key)
                res.append(analyse(P9, S, f'anneal(9,s={size},seed={seed})'))
        print('q=9 size', size, 'found', len(found.get(size, ())), round(time.time() - t0, 1), file=sys.stderr)
    P27 = pg.PG2(27)
    res.append(analyse(P27, sets.S_A(P27), 'S_A(27)'))
    res.append(analyse(P27, sets.S_A(P27, Q=9), 'S_A(27,Q=9)'))
    for size in (55,):
        S = sets.anneal(P27, 4, size, seed=1, steps=1500000)
        if S is not None:
            res.append(analyse(P27, S, f'anneal(27,s={size})'))
        print('q=27 size', size, S is not None, round(time.time() - t0, 1), file=sys.stderr)
    P81 = pg.PG2(81)
    for Q in (3, 9, 27):
        res.append(analyse(P81, sets.S_A(P81, Q=Q), f'S_A(81,Q={Q})'))
    print('total', round(time.time() - t0, 1), file=sys.stderr)
    json.dump(res, open(OUT / 'char3_codeword.json', 'w'), indent=1, default=str)
    for r in res:
        print({k: r[k] for k in r if k not in ('d_hist',)})


if __name__ == '__main__':
    main()
