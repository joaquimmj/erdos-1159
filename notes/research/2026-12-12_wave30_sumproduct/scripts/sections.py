"""Line sections of the test sets: cross-ratios of collinear 4-tuples.
In PG(2,3^r) the Frobenius-built (1..4)-sets have every 4-section an F_3-subline (cross-ratio -1).
For the prime witnesses the fraction of 4-tuples (in one fixed order) with cross-ratio -1 is compared with 1/(q-2) (cf. XR-crossratio)."""
import os, itertools, numpy as np
from gf import GF, Plane, read_witness
from constructions import baer, hermitian, two_graph
from energy import all_lines

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))


def crossratios(F, pts):
    P = np.array(pts)
    vals = []
    for L in all_lines(F):
        on = [tuple(v) for v in P if F.add[F.add[F.mul[v[0], L[0]], F.mul[v[1], L[1]]], F.mul[v[2], L[2]]] == 0]
        if len(on) < 4:
            continue
        for quad in itertools.combinations(on, 4):
            for (i, j) in [(0, 1), (0, 2), (1, 2)]:
                d = lambda a, b: F.sub(F.mul[a[i], b[j]], F.mul[a[j], b[i]])
                ds = [d(a, b) for a, b in itertools.combinations(quad, 2)]
                if all(ds):
                    a, b, c, e = quad
                    num = F.mul[d(a, c), d(b, e)]; den = F.mul[d(a, e), d(b, c)]
                    vals.append(int(F.mul[num, F.inv[den]]))
                    break
    return vals


def main():
    out = open(os.path.join(HERE, '..', 'out', 'sections.txt'), 'w')
    def log(s):
        print(s); out.write(s + '\n')
    log('# name q #4-subsets-of-sections harmonic_fraction reference_1/(q-2) distinct_cross_ratio_values')
    for (p, r) in [(3, 2), (3, 3)]:
        F = GF(p, r); Pl = Plane(F)
        for name, S in [('baer', baer(Pl)), ('hermitian', hermitian(Pl)), ('twograph', two_graph(Pl))]:
            ld = Pl.loads(S)
            if ld.min() == 0:
                Z = np.where(ld == 0)[0]; common = np.where(Pl.inc[:, Z].all(axis=1))[0]
                if not len(common):
                    continue
                S = sorted(set(S) | {int(common[0])})
            if Pl.loads(S).min() < 1 or Pl.loads(S).max() > 4:
                continue
            v = crossratios(F, [Pl.pts[i] for i in S])
            m1 = int(F.neg[1])
            log('%s_q%d %d %d %.3f %.3f %s' % (name, F.q, F.q, len(v), np.mean([x == m1 for x in v]), 1 / (F.q - 2), sorted(set(v))))
    for path, p in [('results/q11_cap4.txt', 11), ('results/q13_cap5.txt', 13), ('results/q17_cap5.txt', 17), ('results/q19_cap5.txt', 19),
                    ('notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt', 41)]:
        F = GF(p)
        pts = [tuple(int(c) % p for c in v) for v in read_witness(os.path.join(ROOT, path))]
        v = crossratios(F, pts)
        log('witness_p%d %d %d %.3f %.3f #distinct=%d' % (p, p, len(v), np.mean([x == p - 1 for x in v]), 1 / (p - 2), len(set(v))))
    out.close()


if __name__ == '__main__':
    main()
