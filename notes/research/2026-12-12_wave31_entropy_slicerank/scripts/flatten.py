"""Flattening ranks of collinearity tensors restricted to S (memo section 2.3).
T1(P,Q,R) = [P,Q,R collinear] (degenerate triples included); T2 = [P,Q,R distinct and collinear].
Flattening P | (Q,R) is an s x s^2 matrix; its rank bounds the slice rank from above.
Also: rank of the line-incidence matrix A[lines,S] (code matroid), and points of S with no tangent.
Ranks over F_r for r in {2,3,char,1000003}; rank mod 1000003 is a proxy for the rank over Q
(equal except for finitely many primes)."""
import random
import numpy as np
from sets import load, plane, NAMES
from linalg import rank_mod

BIG = 1000003
rng = random.Random(4)

def tensors(P, S):
    s = len(S); idx = {v: i for i, v in enumerate(S)}
    T1 = np.zeros((s, s * s), dtype=np.int64); T2 = np.zeros((s, s * s), dtype=np.int64)
    Sset = set(S)
    for i in range(s):
        T1[:, i * s + i] = 1
    for j in range(s):
        for k in range(s):
            if j == k:
                continue
            L = P.line_of[(S[j], S[k])]
            for x in P.lines[L]:
                if x in Sset:
                    T1[idx[x], j * s + k] = 1
                    if x != S[j] and x != S[k]:
                        T2[idx[x], j * s + k] = 1
    return T1, T2

def run(name, S, P, q, C):
    s = len(S); ld = P.loads(S); Sset = set(S)
    notan = sum(1 for x in S if all(ld[j] >= 2 for j in P.pt_lines[x]))
    A = np.array([[1 if x in set(P.lines[j]) else 0 for x in S] for j in range(P.N)], dtype=np.int64)
    T1, T2 = tensors(P, S)
    ch = P.F.p
    rs = sorted({2, 3, ch, BIG})
    res = {r: (rank_mod(A, r), rank_mod(T1, r), rank_mod(T2, r)) for r in rs}
    txt = ' '.join(f'r={r}:{a}/{b}/{c}' for r, (a, b, c) in res.items())
    print(f'{name:16s} q={q:3d} s={s:4d} C={C} no-tangent pts={notan:3d} | rank A[.,S]/T1/T2: {txt}', flush=True)

for name in NAMES:
    q, S, lo, C = load(name); P = plane(q)
    if len(S) > 90:
        continue
    run(name, S, P, q, C)
    R = rng.sample(range(P.N), len(S))
    run('  random', R, P, q, max(P.loads(R)))
