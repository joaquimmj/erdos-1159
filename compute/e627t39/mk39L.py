#!/usr/bin/env python3
"""Double-lex cubes of case 6-27, t4 = 39 (NOTE.md 3.6). Every slope config v has key(v) = (orbit index under
c -> beta c + delta, lex-min translate). Cube (i, j, l): slope 0 = R[i]; slope 1 = T1(i)[j] (translation-class reps
with orbit >= i and P_1 = P_1(R[i]), sorted by key); slope 2 = T2(i,j)[l] (configs with key >= key(slope 1) and
P_1, P_2 consistent); forbids: orbit < i on slopes 1..12, key < key(slope 1) on slopes 2..12.
usage: mk39L.py i j [l] [--pow K] [--u]       mk39L.py i --count | mk39L.py i j --count"""
import argparse, sys
from functools import lru_cache
from gentomo import build, dump, P13
from orbits import reps, configs, image
p, CNT = 13, {1: 8, 3: 2, 4: 3}
R = reps(p, CNT); RIDX = {r: n for n, r in enumerate(R)}
C = configs(p, CNT)
ORB = {v: RIDX[min(image(v, b, d, p) for b in range(1, p) for d in range(p))] for v in C}
TCL = {v: min(tuple(v[(c + g) % p] for c in range(p)) for g in range(p)) for v in C}
KEY = {v: (ORB[v], TCL[v]) for v in C}
PK = {v: tuple(sum(n * pow(c, k, p) for c, n in enumerate(v)) % p for k in (1, 2)) for v in C}
def T1(i):
    return sorted({TCL[v] for v in C if ORB[v] >= i and PK[v][0] == PK[R[i]][0]}, key=lambda v: KEY[v])
def T2(i, j):
    v0, v1 = R[i], T1(i)[j]
    return [v for v in C if KEY[v] >= KEY[v1] and PK[v][0] == PK[v0][0] and PK[v][1] == (2 * PK[v1][1] - PK[v0][1]) % p]
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument('ijl', type=int, nargs='+'); ap.add_argument('--pow', type=int, default=0)
    ap.add_argument('--u', action='store_true'); ap.add_argument('--count', action='store_true'); ap.add_argument('--sel', action='store_true')
    a = ap.parse_args(); ijl = a.ijl
    if a.count:
        print(len(T1(ijl[0])) if len(ijl) == 1 else len(T2(*ijl[:2]))); sys.exit()
    i, j = ijl[:2]; v1 = T1(i)[j]
    cfg = {0: list(R[i]), 1: list(v1)}
    if len(ijl) > 2: cfg[2] = list(T2(i, j)[ijl[2]])
    forbid = [(m, v) for v in C if ORB[v] < i for m in range(1, p)]
    forbid += [(m, v) for v in C if ORB[v] >= i and KEY[v] < KEY[v1] for m in range(2, p)]
    sel = None
    if a.sel:     # allowed vectors per slope 2..12 (NOTE.md 6.2): orbit >= i and key >= key(v1)
        sel = {m: [v for v in C if ORB[v] >= i and KEY[v] >= KEY[v1]] for m in range(2, p)}
        forbid = []   # the forbids are implied by the selector clauses (forbidden vectors have no selector)
    cnf = build(**P13, cfg=cfg, forbid=forbid, powers=a.pow, uline=a.u, selv=sel)
    dump(cnf, sys.stdout, f"PG(2,13) 6-27 t4=39 mk39L.py {' '.join(sys.argv[1:])} cfg {cfg}")
