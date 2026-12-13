"""Cross-check a2core against the W40 s3 table (cofactor-free maxima, all lines, admissible d0 <= 10 in W40)."""
import os, sys, json, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import a2core as A

R = os.path.join(A.REPO, 'results')
W30 = os.path.join(A.RES, '2026-12-12_wave30_closure', 'data')


def idxset(q, path, i):
    F = A.Field(q); P = F.all_points()
    return F, P[sorted(json.load(open(path))[i])]


def run(label, F, S, C):
    t = time.time()
    lines = F.all_points()
    best, besta, nb = (0, None), (0, None), 0
    for Lv in lines:
        r = A.analyse_line(F, S, Lv, C, rng=random.Random(1))
        if r is None:
            continue
        if r['best'] and r['best']['d0'] >= 1 and r['best']['size'] > best[0]:
            best = (r['best']['size'], r['best'])
        ba = r['best_adm']
        if ba and ba['d0'] >= 1 and ba['d0'] <= 10 and ba['size'] > besta[0]:
            besta = (ba['size'], ba)
        nb = max(nb, r['null_adm'] or 0)
    print(label, 'q', F.q, 's', len(S), 'best(any d0>=1)', best, 'best(adm,d0<=10)', besta, 'null_adm', nb,
          '%.1fs' % (time.time() - t), flush=True)


if __name__ == '__main__':
    for f, q, C in [('q7_cap4.txt', 7, 4), ('q11_cap4.txt', 11, 4), ('q13_cap5.txt', 13, 5)]:
        F = A.Field(q); S = A.read_coords(os.path.join(R, f), F)
        run(f, F, S, C)
    F, S = idxset(9, os.path.join(W30, 'sets_q9.json'), 0); run('q9_set0', F, S, 4)
