r"""Exploration -> plan: per case and t4, the cheapest set K'(t4) of P0 types (cost = pencil reps) such that the
level-1 LP with all k-points of types in U(t4) = T \ K'(t4) is infeasible. Prints R_tau = {t4 : tau in K'(t4)} and the
run.py commands that certify U(t4) per t4. (The certificates, not this script, are the evidence.)"""
import sys, itertools
from explore1 import lpfeas, p0types, I
REPS = {'7-25': {(4,3,0):62,(5,1,1):66}, '7-26': {(3,4,0):62,(4,2,1):170,(5,0,2):38},
        '7-27': {(2,5,0):38,(3,3,1):222,(4,1,2):170}, '8-27': {(4,2,0):29,(5,0,1):10}, '8-28': {(3,3,0):31,(4,1,1):43},
        '8-29': {(2,4,0):29,(3,2,1):85,(4,0,2):29}, '9-30': {(3,2,0):12,(4,0,1):7}, '9-31': {(2,3,0):12,(3,1,1):19},
        '6-25': {(2,6,0):50,(3,4,1):392,(4,2,2):610,(5,0,3):83}, '7-28': {(1,6,0):14,(2,4,1):170,(3,2,2):340,(4,0,3):62},
        '8-30': {(1,5,0):10,(2,3,1):85,(3,1,2):85}, '8-31': {(1,4,1):43,(2,2,2):140,(3,0,3):31},
        '9-32': {(1,4,0):7,(2,2,1):30,(3,0,2):12}, '10-33': {(2,2,0):6,(3,0,1):3}}
for case, R in REPS.items():
    k, s = map(int, case.split('-')); T = p0types(k, s); assert sorted(T) == sorted(R)
    rng = {a: [] for a in T}; cmds = {}
    for t in [t for t in I.tvecs(s) if 4*t[3] <= k*s]:
        best = None
        for r in range(0, len(T)+1):
            for K in itertools.combinations(T, r):
                U = [a for a in T if a not in K]
                if U and lpfeas(s, t, k, set(U)): continue
                c = sum(R[a] for a in K)
                if best is None or c < best[0]: best = (c, K, U)
        for a in best[1]: rng[a].append(t[3])
        if best[2]: cmds.setdefault(';'.join(','.join(map(str, a)) for a in best[2]), []).append(t[3])
    print(case, {''.join(map(str, a)): v for a, v in rng.items()})
    for U, t4s in cmds.items(): print(f'   python3 run.py {k} {s} "{U}" {",".join(map(str, t4s))}')
