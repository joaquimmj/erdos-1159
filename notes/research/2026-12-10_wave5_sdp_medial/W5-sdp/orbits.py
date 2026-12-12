import numpy as np, itertools, sys, json, math
from sdp3 import Model
from plane import inv_mod_mat
def orbit_size(m, T):
    pl, cn = m.pl, m.cn
    p = pl.p; N = pl.N
    G = p**3*(p*p-1)*(p**3-1)
    T = sorted(T); n = len(T)
    key = cn(T)
    if n == 0: return 1
    if key[0] == 'L' or n <= 3:
        if n == 1: return N
        if n == 2: return N*(N-1)//2
        if key == (3,'t'): return N*(N-1)*(N-p-1)//6
        if key == (3,'c'): return N*math.comb(p+1,3)
        L0 = sorted(pl.lines[0])
        k = n-1 if key[2] else n
        cnt = sum(1 for C in itertools.combinations(L0, k) if cn(C)[-1] == key[-1]) if k >= 4 else math.comb(p+1,k)
        return N*cnt*(p*p if key[2] else 1)
    frames = [f for f in itertools.permutations(T, 4) if all(pl.det3(*t) for t in itertools.combinations(f,3))]
    f0 = frames[0]; M0i = inv_mod_mat(pl.frame_matrix(f0), p)
    st = 0
    for f in frames:
        M = (pl.frame_matrix(f) @ M0i) % p
        if sorted(pl.perm_of_matrix(M)[T].tolist()) == T: st += 1
    return G // st

def true_moments(m, S):
    S = sorted(S)
    cnt = {}
    for k in range(0, 7):
        for T in itertools.combinations(S, k):
            key = m.cn(T)
            if key in m.types: cnt[key] = cnt.get(key, 0) + 1
    y = {}
    for key, Trep in m.types.items():
        y[key] = cnt.get(key, 0) / orbit_size(m, Trep)
    return y

