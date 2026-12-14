"""CP-SAT existence test for the Theorem-C3 configuration types in PG(2,q), q = 9, 27.

A type fixes three centres, their membership (A = in S, B = not in S), the load of every line through
exactly one centre (A: 3, B: 2), the loads of the sides / of the line m through collinear centres, and
requires every line through no centre to have load 1 or 4.  Size s = 2q + u is then forced (table in
deepen.md); it is imposed explicitly as a redundant check.
Symmetry breaking (valid, see deepen.md 3.1): triangle centres (1,0,0),(0,1,0),(0,0,1) and (1,1,1) in S
(the diagonal torus fixes the centres and is regular on points off the sides; T is non-empty);
collinear centres (1,0,0),(0,1,0),(1,1,0) on z=0 and (0,0,1) in S (translations fix z=0 pointwise).

Usage: python3 deepen_types.py q TIME TYPE [TYPE ...]   types: tAAB tAAA tABB tBBB cAAA cAAB cABB cBBB1 cBBB4
Writes one JSON line per run to ../data/deepen_types.jsonl (witness point list if found).
"""
import sys, json, time
from pathlib import Path
from ortools.sat.python import cp_model
import pg

OUT = Path(__file__).resolve().parent.parent / 'data' / 'deepen_types.jsonl'

TYPES = {  # name: (collinear?, membership string, side/m loads, u)
    'tAAA': (False, 'AAA', None, 1), 'tAAB': (False, 'AAB', None, 0),
    'tABB': (False, 'ABB', None, 5), 'tBBB': (False, 'BBB', None, 4),
    'cAAA': (True, 'AAA', [4], 4), 'cAAB': (True, 'AAB', [3], 3), 'cABB': (True, 'ABB', [2], 2),
    'cBBB1': (True, 'BBB', [1], 1), 'cBBB4': (True, 'BBB', [4], 4)}


def model(P, name):
    col, mem, mload, u = TYPES[name]
    q = P.q; s = 2 * q + u
    if col:
        C = [P.index(v) for v in ((1, 0, 0), (0, 1, 0), (1, 1, 0))]; fix = P.index((0, 0, 1))
    else:
        C = [P.index(v) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]; fix = P.index((1, 1, 1))
    eps = {c: (t == 'A') for c, t in zip(C, mem)}
    nA = mem.count('A')
    k = 0 if nA >= 2 else 3                      # triangle: AAA/AAB k=0, ABB/BBB k=3
    m = cp_model.CpModel()
    X = [m.NewBoolVar(f'x{i}') for i in range(P.N)]
    for c in C:
        m.Add(X[c] == int(eps[c]))
    m.Add(X[fix] == 1)
    for j, L in enumerate(P.lines):
        Ls = set(int(i) for i in L)
        on = [c for c in C if c in Ls]
        ex = sum(X[i] for i in Ls)
        if len(on) == 0:
            b = m.NewBoolVar(f'b{j}'); m.Add(ex == 1 + 3 * b)
        elif len(on) == 1:
            m.Add(ex == 2 + int(eps[on[0]]))
        elif len(on) == 2:
            m.Add(ex == int(eps[on[0]]) + int(eps[on[1]]) + k)
        else:
            m.Add(ex == mload[0])
    m.Add(sum(X) == s)
    return m, X, s


if __name__ == '__main__':
    q = int(sys.argv[1]); tl = float(sys.argv[2]); names = sys.argv[3:]
    P = pg.PG2(q)
    for nm in names:
        m, X, s = model(P, nm)
        sol = cp_model.CpSolver(); sol.parameters.num_search_workers = 1
        sol.parameters.max_time_in_seconds = tl
        t0 = time.time(); st = sol.Solve(m); dt = time.time() - t0
        rec = dict(q=q, type=nm, s=s, status=sol.StatusName(st), time=round(dt, 1), limit=tl)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            S = [i for i in range(P.N) if sol.Value(X[i])]
            x = P.loads(S); assert x.min() >= 1 and x.max() <= 4 and len(S) == s
            rec['points'] = [list(P.pts[i]) for i in S]
        print(json.dumps({k: v for k, v in rec.items() if k != 'points'}), flush=True)
        with open(OUT, 'a') as f:
            f.write(json.dumps(rec) + '\n')
