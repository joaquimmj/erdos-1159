"""(a) sanity check of the Lovász–Schrijver / Rédei bound used in the memo:
    min #directions over non-linear functions (exhaustive q = 5, 7 is too big ->
    q = 5 exhaustive, q = 7, 9 random + monomials + F_3-linear maps at q = 9);
(b) non-special directions of witness sets: for every line l and m on l, are the
    loads of the q lines through m (other than l) all equal?"""
import itertools, random, sys
from plane import Plane, read_witness
from nu import load_set


def ndirs(F, f):
    q = F.q
    return len({F.mul[F.sub(f[b], f[a])][F.inv[F.sub(b, a)]]
                for a in range(q) for b in range(a + 1, q)})  # determined finite slopes


def is_linear(F, f):
    q = F.q
    a = F.sub(f[1], f[0])
    return all(f[x] == F.add[F.mul[a][x]][f[0]] for x in range(q))


def part_a():
    for q, mode in ((5, 'all'), (7, 'rand'), (9, 'rand'), (11, 'rand')):
        P = Plane(q)
        F = P.F
        best = q + 1
        fs = (itertools.product(range(q), repeat=q) if mode == 'all' else
              ([tuple(random.Random(s).randrange(q) for _ in range(q)) for s in range(20000)] +
               [tuple(F.pw(x, e) for x in range(q)) for e in range(2, q)]))
        for f in fs:
            if is_linear(F, f):
                continue
            # count determined directions among the q+1 (vertical never determined)
            best = min(best, ndirs(F, f))
        extra = ''
        if q == 9:
            f3 = tuple(F.pw(x, 3) for x in range(q))
            extra = ' ; x^3 (F_3-linear) determines %d' % ndirs(F, f3)
        print('q=%d (%s): min #determined directions of non-linear f = %d ; (q+3)/2 = %.1f%s'
              % (q, mode, best, (q + 3) / 2, extra))


def part_b(q, path):
    P = Plane(q)
    S = load_set(P, path)
    load = P.loads(S)
    nonspecial = 0
    for l in range(len(P.lines)):
        for m in P.lines[l]:
            ls = {load[j] - (1 if m in S else 0) for j in P.pt_lines[m] if j != l}
            if len(ls) == 1:
                nonspecial += 1
    print('q=%d %s |S|=%d: non-special (line, direction) flags = %d of %d'
          % (q, path.split('/')[-1], len(S), nonspecial, len(P.lines) * (q + 1)))


if __name__ == '__main__':
    part_a()
    R = '../../../../results/'
    for q, path in ((7, R + 'q7_cap4.txt'), (9, '../data/q9_baer.txt'), (9, '../data/q9_unital.txt'),
                    (9, '../data/cap_q9_C4.txt'), (13, R + 'q13_cap5.txt'), (17, R + 'q17_cap5.txt'),
                    (19, R + 'q19_cap5.txt'), (27, '../data/q27_subfield_completion_C6.txt')):
        part_b(q, path)
