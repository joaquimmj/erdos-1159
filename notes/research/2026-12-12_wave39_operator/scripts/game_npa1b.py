"""Block-diagonalised version of game_npa1 (same relaxation, irreducible blocks of the
type algebra); more stable numerically.  Usage: python3 game_npa1b.py q C"""
import sys, json, time
SLACK = 0.0
import numpy as np, cvxpy as cp
from math import comb
from typealg import TypeAlgebra, blocks, transpose
from game_npa1 import build

def run(q, C, solver='CLARABEL', window=True):
    t0 = time.time()
    A, w, J0, J1, cons, Lsym, size = build(q, C)
    Qs = blocks(A)
    # sanity: blocks really block-diagonalise a random element of the left algebra
    R = len(A.T); m = np.random.default_rng(3).standard_normal(R)
    for tt, i in A.idx.items(): m[A.idx[transpose(tt)]] = m[i]
    S = A.sym_left(m); S = (S + S.T) / 2
    Qall = np.hstack(Qs); B = Qall.T @ S @ Qall
    off = B.copy(); pos = 0
    for Q in Qs:
        k = Q.shape[1]; off[pos:pos + k, pos:pos + k] = 0; pos += k
    blockdefect = float(np.abs(off).max() / np.abs(B).max())
    t = cp.Variable()
    bl = [Q.T @ Lsym @ Q for Q in Qs]
    bl = [(b + b.T) / 2 for b in bl]
    pc = [b + t * np.eye(b.shape[0]) >> 0 for b in bl]
    prob = cp.Problem(cp.Minimize(t), cons + pc + [t >= -1])
    prob.solve(solver=solver)
    res = {'q': q, 'C': C, 'types': R, 'blocks': [Q.shape[1] for Q in Qs], 'blockdefect': blockdefect,
           'tmin': float(t.value), 'status': prob.status, 'w': np.round(w.value, 5).tolist()}
    if window and t.value < 1e-6:
        out = []
        for sense in (cp.Minimize, cp.Maximize):
            tt = cp.Variable()
            pr = cp.Problem(sense(size), cons + [b + SLACK * np.eye(b.shape[0]) >> 0 for b in bl])
            pr.solve(solver=solver)
            out.append((float(pr.value), pr.status))
        res['size_range'] = out
    disc = (C * q + C + 1) ** 2 / 4 - C * (q * q + q + 1)
    res['moment_window'] = None if disc < 0 else [(C * q + C + 1) / 2 - disc ** 0.5, (C * q + C + 1) / 2 + disc ** 0.5]
    res['sec'] = round(time.time() - t0, 1)
    return res

if __name__ == '__main__':
    q, C = int(sys.argv[1]), int(sys.argv[2])
    print(json.dumps(run(q, C)))
