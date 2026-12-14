"""Largest intersection of a stored set S with a nondegenerate conic (exact over all conics
through >= 3 points of S when all triples are used; else a lower bound from sampled triples).
Method: send a triple of S to the coordinate triangle; conics through it are
a*y2*y3 + b*y1*y3 + c*y1*y2 = 0 with abc != 0; each further point of S is a line condition on (a:b:c).
Purpose: characteristic-3 consistency test of the conic theorem of conic_mixing.md
(external notes research/alteration, fc1a5e3), which is claimed only at primes.
Usage: python3 -B conic_max.py
"""
import sys, json, random, itertools
import numpy as np
from plane import PG

random.seed(5)
WIT = '/home/user/erdos-1159/results/'
W32 = '/home/user/erdos-1159/notes/research/2026-12-12_wave32_mobius_helfgott/data/'


def det3(F, M):
    m = lambda a, b: F.mul[a, b]
    a, s = F.add, F.sub
    t1 = m(M[0][0], s(m(M[1][1], M[2][2]), m(M[1][2], M[2][1])))
    t2 = m(M[0][1], s(m(M[1][0], M[2][2]), m(M[1][2], M[2][0])))
    t3 = m(M[0][2], s(m(M[1][0], M[2][1]), m(M[1][1], M[2][0])))
    return a[s(t1, t2), t3]


def inv3(F, M):
    d = det3(F, M)
    if d == 0:
        return None
    di = F.inv[d]
    C = [[0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r = [x for x in range(3) if x != i]; c = [y for y in range(3) if y != j]
            minor = F.sub(F.mul[M[r[0]][c[0]], M[r[1]][c[1]]], F.mul[M[r[0]][c[1]], M[r[1]][c[0]]])
            if (i + j) % 2:
                minor = F.neg[minor]
            C[j][i] = F.mul[minor, di]   # adjugate transpose
    return C


def max_conic(G, S, ntrip=None):
    F = G.F; q = G.q
    S = list(S)
    Pd = G.P   # dual coords of candidate (a:b:c) = points of PG(2,q)
    trip = list(itertools.combinations(range(len(S)), 3))
    if ntrip and len(trip) > ntrip:
        trip = random.sample(trip, ntrip)
    best = 0; bestinfo = None
    nz = (Pd != 0).all(axis=1)    # abc != 0  -> nondegenerate
    for (i, j, k) in trip:
        M = [[int(G.P[S[t]][r]) for t in (i, j, k)] for r in range(3)]   # columns = points
        Mi = inv3(F, M)
        if Mi is None:
            continue
        cnt = np.zeros(G.N, int)
        for t in range(len(S)):
            if t in (i, j, k):
                continue
            Q = [int(x) for x in G.P[S[t]]]
            y = [F.add[F.add[F.mul[Mi[r][0], Q[0]], F.mul[Mi[r][1], Q[1]]], F.mul[Mi[r][2], Q[2]]] for r in range(3)]
            u = (F.mul[y[1], y[2]], F.mul[y[0], y[2]], F.mul[y[0], y[1]])
            ev = F.add[F.add[F.mul[u[0], Pd[:, 0]], F.mul[u[1], Pd[:, 1]]], F.mul[u[2], Pd[:, 2]]]
            cnt += (ev == 0)
        cnt[~nz] = -1
        c = int(cnt.max()) + 3
        if c > best:
            best = c; bestinfo = (i, j, k)
    return best


def read_set(G, path):
    S = []
    for l in open(path):
        l = l.strip()
        if not l or l[0] == '#':
            continue
        S.append(G.idx[G.normalize(tuple(int(x) % G.q for x in l.split()[:3]))])
    return S


def main():
    rows = []
    G = PG(27)
    S = json.load(open(W32 + 'sets_q27.json'))[0]
    print('q=27 (1..4)-set, |S|=%d: max |S cap conic| (all triples) = %d' % (len(S), max_conic(G, S)), flush=True)
    G = PG(9)
    for k, S in enumerate(json.load(open(W32 + 'sets_q9.json'))[:6]):
        print('q=9 set #%d |S|=%d maxload=%d: max conic = %d' % (k, len(S), G.I[:, S].sum(axis=1).max(), max_conic(G, S)), flush=True)
    for (q, f) in ((7, 'q7_cap4.txt'), (11, 'q11_cap4.txt'), (13, 'q13_cap5.txt'), (17, 'q17_cap5.txt'), (19, 'q19_cap5.txt')):
        G = PG(q); S = read_set(G, WIT + f)
        print('p=%d %s |S|=%d: max conic = %d' % (q, f, len(S), max_conic(G, S)), flush=True)


if __name__ == '__main__':
    main()
