"""s4: maximum cofactor-free alignment on the structured witness sets of the repo at p = 29..101 (Singer-orbit,
PSL(2,7), G48, A5 and other invariant cap-5 / cap-7 sets), at their own cap C (k = C-1), against the W40 null
model (each direction keeps its eps-profile, defect intercepts re-drawn uniformly).  Lines: up to NL random lines
meeting S plus the NB lines with the most clean directions.  Per line and per d0 <= 0.3p present among the clean
directions: exact largest aligned M' (max_fit, base-trial budget), its A2* bound (actual mean rho over M'), and the
null maximum.  Output: ../data/s4_witness_alignment.json"""
import os, sys, json, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import pgp

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
W16 = os.path.join(pgp.RES, '2026-12-10_wave16_nearcube_ratio_cap5data', 'W16-cap5data', 'wit')
SW = os.path.join(pgp.RES, '2026-12-11_sweep_p41_151', 'witnesses')

SETS = [('p29_cap5_singer_s78', 29, os.path.join(W16, 'PG2_29_cap5_s78_1.txt'), 5),
        ('p31_cap5_s75', 31, os.path.join(W16, 'PG2_31_cap5_s75_1.txt'), 5),
        ('p37_cap5_s77', 37, os.path.join(W16, 'PG2_37_cap5_s77_1.txt'), 5),
        ('p41_cap5_G48', 41, os.path.join(SW, 'p41_K5.txt'), 5),
        ('p43_cap5_psl27_s101', 43, os.path.join(W16, 'PG2_43_cap5_s101_1.txt'), 5),
        ('p59_cap7_A5', 59, os.path.join(SW, 'p59_K7.txt'), 7),
        ('p71_cap7', 71, os.path.join(SW, 'p71_K7.txt'), 7),
        ('p83_cap7', 83, os.path.join(SW, 'p83_K7.txt'), 7),
        ('p101_cap7', 101, os.path.join(SW, 'p101_K7.txt'), 7)]


def line_items(D, k, p):
    dd = {}
    for m, cnt in D['n'].items():
        if D['clean'][m]:
            roots = pgp.defect(cnt, k, p)
            dd[m] = dict(co=pgp.poly_from_roots(roots, p), d=len(roots), rho=pgp.rho(cnt, k), cnt=cnt)
    return dd


def best_on_line(dd, p, k, e, d0max, budget):
    best = (0, None, None)
    for d0 in sorted(set(v['d'] for v in dd.values())):
        if d0 < 1 or d0 > d0max:
            continue
        items = [(m, dd[m]['co']) for m in dd if dd[m]['d'] == d0]
        sz, ss = pgp.max_fit(items, 1, d0, p, budget=[budget])
        if sz > best[0]:
            rb = float(np.mean([dd[m]['rho'] for m, _ in ss])) if ss else 0.0
            best = (sz, d0, pgp.a2star(p, e, k, d0, rb))
    return best


def main():
    NL, NB, BUD = 25, 5, 20000
    rng = random.Random(43)
    res = {}
    for label, p, path, C in SETS:
        t0 = time.time()
        G = pgp.PG(p); S = pgp.read_coords(path, G)
        ld = G.loads(S)
        assert ld.min() >= 1 and ld.max() <= C, (label, ld.min(), ld.max())
        k = C - 1; d0max = int(0.3 * p)
        lines = [l for l in range(G.N) if ld[l] >= 1]
        cand = rng.sample(lines, min(NL, len(lines)))
        # lines with most clean directions (scan a random 150)
        scan = rng.sample(lines, min(150, len(lines)))
        Sset = set(S)
        cc = []
        for l in scan:
            V = next(x for x in G.line_points(G.pts[l]) if x in Sset)
            D = pgp.pencil_data(G, S, G.pts[l], V, C)
            cc.append((sum(D['clean'].values()), l))
        cand += [l for _, l in sorted(cc, reverse=True)[:NB]]
        rows = []
        for l in cand:
            V = next(x for x in G.line_points(G.pts[l]) if x in Sset)
            D = pgp.pencil_data(G, S, G.pts[l], V, C)
            dd = line_items(D, k, p)
            dadm = min(p - 1, (k * (p - 2) - D['e']) // (k - 1))  # A2 admissible: h <= p-2, d0 < p
            real = best_on_line(dd, p, k, D['e'], d0max, BUD)
            realA = best_on_line(dd, p, k, D['e'], dadm, BUD)
            dmin = min((v['d'] for v in dd.values()), default=None)
            # null model
            for m in dd:
                prof = sorted(((int(x) - 1) % k for x in dd[m]['cnt']), reverse=True)
                prof = [x for x in prof if x]
                cs = rng.sample(range(p), len(prof))
                dd[m]['co'] = pgp.poly_from_roots(sum(([c] * x for c, x in zip(cs, prof)), []), p)
            null = best_on_line(dd, p, k, D['e'], d0max, BUD)
            nullA = best_on_line(dd, p, k, D['e'], dadm, BUD)
            rows.append(dict(l=l, e=D['e'], w=D['w'], nclean=len(dd),
                             nclean_lowd=sum(1 for v in dd.values() if 1 <= v['d'] <= d0max),
                             real=[real[0], real[1], round(real[2], 2) if real[2] else None],
                             null=[null[0], null[1]], dmin=dmin, dadm=dadm,
                             realA=[realA[0], realA[1], round(realA[2], 2) if realA[2] else None],
                             nullA=[nullA[0], nullA[1]]))
        mr = max(r['real'][0] for r in rows); mn = max(r['null'][0] for r in rows)
        ratio = max((r['real'][0] / r['real'][2] for r in rows if r['real'][2]), default=0)
        res[label] = dict(p=p, C=C, s=len(S), rows=rows, max_real=mr, max_null=mn, max_ratio_to_A2star=ratio,
                          max_clean=max(r['nclean'] for r in rows), max_clean_lowd=max(r['nclean_lowd'] for r in rows))
        res[label]['max_realA'] = max(r['realA'][0] for r in rows); res[label]['max_nullA'] = max(r['nullA'][0] for r in rows)
        res[label]['min_dmin_over_p'] = min(r['dmin'] for r in rows if r['dmin'] is not None) / p
        res[label]['max_ratioA'] = max((r['realA'][0] / r['realA'][2] for r in rows if r['realA'][2] and r['realA'][2] != float('inf')), default=0)
        print(label, 'min d/p %.2f' % res[label]['min_dmin_over_p'], 'admissible-d0 aligned real/null %d/%d ratio %.3f' % (res[label]['max_realA'], res[label]['max_nullA'], res[label]['max_ratioA']), 's=%d' % len(S), 'max clean dirs %d (d0<=0.3p: %d)' % (res[label]['max_clean'], res[label]['max_clean_lowd']),
              'max aligned real/null %d/%d' % (mr, mn), 'max |M\'|/A2* %.3f' % ratio, '%.0fs' % (time.time() - t0), flush=True)
    json.dump(res, open(os.path.join(OUT, 's4_witness_alignment.json'), 'w'))


if __name__ == '__main__':
    main()
