"""Compute the full setwise stabiliser of S in PGL(3,p) (= collineation stabiliser, p prime)
by exhaustive frame matching with invariant pruning.  usage: stab.py file p"""
import sys, numpy as np
from collections import Counter, defaultdict
from pg import *

def lineidx_fn(p):
    def idx(v):
        a, b, c = norm(v, p)
        return key((a, b, c), p)
    return idx

def analyse(path, p, verbose=True):
    S = read_set(path, p)
    n = len(S)
    ld, L, M = loads(S, p)
    ldict = {key(tuple(l), p): int(c) for l, c in zip(L, ld)}
    # pair loads
    PL = np.zeros((n, n), dtype=np.int64)
    for i in range(n):
        cr = np.cross(S[i][None, :], S) % p
        for j in range(n):
            if i != j:
                PL[i, j] = ldict[key(norm(cr[j], p), p)]
    # profile: multiset of loads of lines through P (all lines)
    prof = []
    for i in range(n):
        through = M[:, i]
        prof.append(tuple(sorted(Counter(ld[through]).items())))
    # refine with pair-load multiset
    prof2 = [(prof[i], tuple(sorted(Counter(PL[i][np.arange(n) != i]).items()))) for i in range(n)]
    cls = defaultdict(list)
    for i, pr in enumerate(prof2): cls[pr].append(i)
    classes = sorted(cls.values(), key=len)
    Skeys = set(key(tuple(v), p) for v in S)
    # choose frame
    order = [i for c in classes for i in c]
    def collinear(a, b, c):
        return det3([S[a], S[b], S[c]], p) == 0
    P = [order[0]]
    for i in order:
        if len(P) == 1 and i != P[0]: P.append(i)
        elif len(P) == 2 and not collinear(P[0], P[1], i): P.append(i)
        elif len(P) == 3 and all(not collinear(*t) for t in [(P[0], P[1], i), (P[0], P[2], i), (P[1], P[2], i)]): P.append(i); break
    cl = {i: prof2[i] for i in range(n)}
    C = [[j for j in range(n) if prof2[j] == prof2[P[k]]] for k in range(4)]
    gens = []
    count = 0
    test_idx = list(range(n))
    for q1 in C[0]:
        for q2 in C[1]:
            if q2 == q1 or PL[q1, q2] != PL[P[0], P[1]]: continue
            for q3 in C[2]:
                if q3 in (q1, q2) or PL[q1, q3] != PL[P[0], P[2]] or PL[q2, q3] != PL[P[1], P[2]]: continue
                if collinear(q1, q2, q3): continue
                for q4 in C[3]:
                    if q4 in (q1, q2, q3): continue
                    if PL[q1, q4] != PL[P[0], P[3]] or PL[q2, q4] != PL[P[1], P[3]] or PL[q3, q4] != PL[P[2], P[3]]: continue
                    g = frame_map([S[i] for i in P], [S[i] for i in (q1, q2, q3, q4)], p)
                    if g is None: continue
                    img = (S @ g.T) % p
                    ok = True
                    for v in img:
                        if key(norm(v, p), p) not in Skeys: ok = False; break
                    if ok:
                        count += 1; gens.append(g)
    return S, ld, count, gens, classes

def element_order(g, p):
    I = np.eye(3, dtype=np.int64); A = g.copy(); k = 1
    while True:
        # scalar?
        if A[0,1]==A[0,2]==A[1,0]==A[1,2]==A[2,0]==A[2,1]==0 and A[0,0]==A[1,1]==A[2,2]: return k
        A = (A @ g) % p; k += 1

if __name__ == '__main__':
    path, p = sys.argv[1], int(sys.argv[2])
    S, ld, count, gens, classes = analyse(path, p)
    print(path, 'p', p, '|S|', len(S), 'hist', dict(sorted(Counter(ld).items())))
    print('|Stab|', count, 'point-class sizes', [len(c) for c in classes])
    oc = Counter(element_order(g, p) for g in gens)
    print('element orders', dict(sorted(oc.items())))
