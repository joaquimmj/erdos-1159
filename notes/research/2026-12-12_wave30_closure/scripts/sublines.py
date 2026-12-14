# (a) Exact random baseline for diag_any:  1 - (1 - (s-4)/(N-4))^3.
# (b) Harmonic closure of full lines: for each line L with |S n L| >= 4 (resp. = C), is S n L closed under
#     harmonic conjugation (for every ordered triple a,b,c in S n L, the harmonic conjugate of c wrt a,b is in S)?
#     In char 3 a 4-point line is closed iff it is a Baer/F_3-subline PG(1,3).
import json, itertools
import numpy as np
from pg import PG, read_coords

DATA = '../data/'


def line_param(G, L, pts):
    # coordinates t in F_q u {inf} of points on line L, via two fixed points A,B of L: X = A + t B
    F = G.F; Lp = G.Lpts[L]; A, B = G.P[Lp[0]], G.P[Lp[1]]
    par = {}
    for t in range(G.q):
        v = tuple(int(F.add[A[i], F.mul[t, B[i]]]) for i in range(3))
        par[G.idx[G.normalize(v)]] = t
    par[int(Lp[1])] = None  # infinity
    return {x: par[x] for x in pts}


def harm(F, a, b, c):
    # harmonic conjugate d of c wrt a,b on the affine line (None = infinity). Solves (a,b;c,d) = -1.
    add, mul, neg, inv = F.add, F.mul, F.neg, F.inv
    sub = lambda x, y: add[x, neg[y]]
    if None in (a, b, c):
        if c is None:  # midpoint (a+b)/2
            return int(mul[add[a, b], inv[add[1, 1]]]) if F.p != 2 else None
        if a is None: a, b = b, a
        if b is None:  # d = 2a - c
            return int(sub(add[a, a], c))
    # d = (2ab - c(a+b)) / (a + b - 2c)
    den = sub(add[a, b], add[c, c])
    num = sub(add[mul[a, b], mul[a, b]], mul[c, add[a, b]])
    if den == 0:
        return None
    return int(mul[num, inv[den]])


def closed_frac(G, S, kmin):
    Ss = set(S); ld = G.loads(S); F = G.F
    tot = clo = 0; trip = trip_in = 0
    for L in np.nonzero(ld >= kmin)[0]:
        pts = [int(x) for x in G.Lpts[L] if x in Ss]
        par = line_param(G, L, pts); vals = set(par.values())
        ok = True
        for a, b, c in itertools.permutations(pts, 3):
            d = harm(F, par[a], par[b], par[c]); trip += 1
            if d in vals and d != par[c]:
                trip_in += 1
            else:
                ok = False
        tot += 1; clo += ok
    return tot, clo, trip_in / max(trip, 1)


if __name__ == '__main__':
    G9 = PG(9)
    baer = [i for i, v in enumerate(G9.P) if all(int(c) < 3 for c in v)]
    rows = [(G9, baer, 'q=9 Baer', 4)]
    seen = set()
    for S in json.load(open(DATA + 'sets_q9.json')):
        if len(S) not in seen:
            seen.add(len(S)); rows.append((G9, S, 'q=9 s=%d' % len(S), 4))
    G27 = PG(27); rows.append((G27, json.load(open(DATA + 'sets_q27.json'))[0], 'q=27 s=54', 4))
    for q, f, C in [(7, 'q7_cap4.txt', 4), (11, 'q11_cap4.txt', 4), (13, 'q13_cap5.txt', 5),
                    (17, 'q17_cap5.txt', 5), (19, 'q19_cap5.txt', 5), (37, 'cap5_PG2_37_coords.txt', 5)]:
        G = PG(q); rows.append((G, read_coords(DATA + f, G), 'p=%d cap-%d' % (q, C), 4))
    print('%-12s %5s %6s | %-28s | %s' % ('set', 's', 'N', 'diag_any random baseline', '#lines>=4, #harm-closed, frac harmonic triples in S'))
    for G, S, nm, k in rows:
        s, N = len(S), G.N
        base = 1 - (1 - (s - 4) / (N - 4)) ** 3
        tot, clo, fr = closed_frac(G, S, k)
        # random expectation of a harmonic conjugate landing in S n L (given the line has x points): (x-3)/(q-2)
        print('%-12s %5d %6d | %.4f %22s | %d  %d  %.3f' % (nm, s, N, base, '', tot, clo, fr))
