"""s6: q = 9, 27 control.  Re-run the cofactor-free exact alignment search (the W40 implementation, imported read-only
from 2026-12-12_wave40_defect_ilp/scripts) on the char-3 cap-4 sets (q = 9 sets 0..2 of wave 30, the q = 27 54-set),
on a random sample of lines, real vs null, and compare the largest aligned M' with the symmetry ceiling (q-1)/2 of
Theorem SA (stated there for prime fields).  Output: ../data/s6_char3.json"""
import os, sys, json, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
W40 = os.path.normpath(os.path.join(HERE, '..', '..', '2026-12-12_wave40_defect_ilp', 'scripts'))
sys.path.insert(0, W40)
import common  # noqa: E402  (W40)
import s3_align  # noqa: E402  (W40)

OUT = os.path.join(HERE, '..', 'data')


def main():
    W30 = os.path.join(common.RES, '2026-12-12_wave30_closure', 'data')
    sets = [(f'q9_set{i}', 9, common.load_index_set(os.path.join(W30, 'sets_q9.json'), i)) for i in range(3)]
    sets.append(('q27_54set', 27, common.load_index_set(os.path.join(W30, 'sets_q27.json'), 0)))
    res = {}
    for label, q, S in sets:
        t0 = time.time()
        ml = 40 if q == 27 else None
        real = s3_align.analyse(label, q, S, 4, cof=False, max_lines=ml)
        null = s3_align.analyse(label, q, S, 4, cof=False, null_seed=3, max_lines=ml)
        def mx(rs):
            return max(((v[0], int(d0)) for r in rs for d0, v in r['cf'].items() if int(d0) >= 1), default=(0, 0))
        mr, mn = mx(real), mx(null)
        full = sum(1 for r in real for d0, v in r['cf'].items() if int(d0) >= 1 and v[0] == r['d_hist'].get(int(d0), -1)
                   and v[0] >= 6)
        res[label] = dict(q=q, s=len(S), lines=len(real), max_real=mr, max_null=mn, sym_ceiling=(q - 1) // 2,
                          lines_fully_aligned_ge6=full)
        print(label, res[label], '%.0fs' % (time.time() - t0), flush=True)
    json.dump(res, open(os.path.join(OUT, 's6_char3.json'), 'w'))


if __name__ == '__main__':
    main()
