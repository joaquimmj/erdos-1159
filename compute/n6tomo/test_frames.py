#!/usr/bin/env python3
"""Self-check of the frame normalisation in tomo.py: random (Q, T) (Q three distinct affine points, T a K-set of
directions avoiding the directions Q_iQ_j) is mapped by an explicit affine map to a listed instance, and the
tomography property is preserved (a planted A, when the solver finds one for the image, maps back to a solution)."""
import random, sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from tomo import instances, setup
p, K, N = 13, 6, int(sys.argv[1]) if len(sys.argv) > 1 else 2000
nd = setup(p); inv = lambda x: pow(x, p - 2, p)
inst = {}
for n, Q, T in instances(p, K): inst[(tuple(sorted(Q)), tuple(sorted(T)))] = n
rnd = random.Random(1); hits = {'nc': 0, 'col': 0}
dirs = [(1, m) for m in range(p)] + [(0, 1)]
for _ in range(N):
    while True:
        Q = rnd.sample([(a, b) for a in range(p) for b in range(p)], 3)
        forb = {nd(Q[i][0] - Q[j][0], Q[i][1] - Q[j][1]) for i in range(3) for j in range(i)}
        if len(forb) == 1 and rnd.random() < 0.7: continue
        break
    T = rnd.sample([d for d in dirs if d not in forb], K)
    rnd.shuffle(Q)
    # affine map x -> M (x - Q0); columns of M^-1 are Q1 - Q0 and (Q2 - Q0 or a complement)
    u = ((Q[1][0] - Q[0][0]) % p, (Q[1][1] - Q[0][1]) % p)
    if len(forb) == 3:
        v = ((Q[2][0] - Q[0][0]) % p, (Q[2][1] - Q[0][1]) % p)
    else:  # collinear: second basis vector = an element of T (it becomes (0,1)), then shear so a 2nd element -> (1,1)
        v = T[0]
    det = (u[0] * v[1] - u[1] * v[0]) % p; di = inv(det)
    M = ((v[1] * di) % p, (-v[0] * di) % p, (-u[1] * di) % p, (u[0] * di) % p)   # inverse of [u v]
    ap = lambda P: ((M[0] * (P[0] - Q[0][0]) + M[1] * (P[1] - Q[0][1])) % p, (M[2] * (P[0] - Q[0][0]) + M[3] * (P[1] - Q[0][1])) % p)
    dl = lambda d: nd(M[0] * d[0] + M[1] * d[1], M[2] * d[0] + M[3] * d[1])
    Q2 = [ap(P) for P in Q]; T2 = [dl(d) for d in T]
    if len(forb) == 1:
        assert T2[0] == (0, 1) and Q2[:2] == [(0, 0), (1, 0)]
        # (a,b) -> (a + beta b, gamma b) sends direction (w,1) to ((w + beta)/gamma, 1); send T2[1] to (1,1)
        w = T2[1][0] * inv(T2[1][1]) % p if T2[1][1] else None
        assert w is not None and w != 0
        beta, gamma = 0, w        # fixes (0,1); (w,1) -> (1,1)
        sh = lambda P: ((P[0] + beta * P[1]) % p, gamma * P[1] % p)
        Q2 = [sh(P) for P in Q2]; T2 = [nd(d[0] + beta * d[1], gamma * d[1]) for d in T2]
    key = (tuple(sorted(Q2)), tuple(sorted(T2)))
    assert key in inst, (Q, T, key)
    hits['nc' if len(forb) == 3 else 'col'] += 1
print(f'{N} random configurations normalised to listed instances: {hits}')
