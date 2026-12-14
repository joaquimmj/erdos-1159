"""Summaries of out/*.txt for the memo tables."""
import collections
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out')


def rows(fn):
    return [l.split() for l in open(os.path.join(OUT, fn)) if l[:1].isdigit()]


def skew_table(fn, label):
    by = collections.defaultdict(list)
    for r in rows(fn):
        by[int(r[1])].append(r)
    print(f"## {label}: per k over p in 101..503 (5 seeds each)")
    print("k  max|err|/p  mean|err|/p  max|err|/p^1.5  max|err|/(sigma p^1.5)  M/(sigma p) range (p<=251)")
    for k in sorted(by):
        v = by[k]
        e1 = [abs(float(x[6])) for x in v]
        e2 = [abs(float(x[7])) for x in v]
        main = [float(x[5]) for x in v]
        ps = [int(x[0]) for x in v]
        rel = [abs(float(x[4]) - m) / (m / (p * p + p + 1) * p ** 1.5) for x, m, p in zip(v, main, ps)]
        Ms = [float(x[9]) for x in v if float(x[9]) > 0]
        print(f"{k}  {max(e1):.2f}  {sum(e1)/len(e1):.2f}  {max(e2):.3f}  {max(rel):.2f}  "
              f"{min(Ms):.2f}-{max(Ms):.2f}")


def deg_table():
    by = collections.defaultdict(list)
    for r in rows('deg_uniform_503.txt'):
        by[(int(r[1]), int(r[3]))].append(float(r[8]))
    print("## degree-uniform, p = 503: skew/(sigma N), 3 seeds; columns k = 1,2,3,5")
    Ds = sorted(set(d for d, _ in by))
    for D in Ds:
        cells = []
        for k in (1, 2, 3, 5):
            v = by[(D, k)]
            cells.append(f"{min(v):.2f}-{max(v):.2f}")
        print(f"D={D} theta={__import__('math').log(D)/__import__('math').log(503):.2f}: " + "  ".join(cells))


def cover_table(fn, label):
    by = collections.defaultdict(list)
    for r in rows(fn):
        p, k = int(r[0]), int(r[2])
        by[k].append((p, int(r[6]) / p, int(r[7]) / p, float(r[8]) / p))
    print(f"## {label}: min |E| to block the skew lines, in units of p (lower = ceil(skew/M), greedy)")
    for k in sorted(by):
        v = by[k]
        print(f"k={k}: lower/p {min(x[1] for x in v):.2f}-{max(x[1] for x in v):.2f}, "
              f"greedy/p {min(x[2] for x in v):.2f}-{max(x[2] for x in v):.2f}, lemma threshold sigma/2 = {v[0][3]:.4f}")


if __name__ == "__main__":
    skew_table('skew_conics.txt', 'k random conics')
    skew_table('skew_cubics.txt', 'k random cubics')
    deg_table()
    cover_table('cover_conics.txt', 'conics')
    cover_table('cover_cubics.txt', 'cubics')
