#!/usr/bin/env python3
"""Independent check of a point-set file for PG(2,p): recompute every line load with numpy (dot products mod p).
Point index convention (same as hk.c): i < p^2 -> (i//p, i%p, 1); p^2 <= i < p^2+p -> (i-p^2, 1, 0); else (1,0,0).
Lines use the same coordinates as dual vectors. Prints size, max load, number of external lines.
usage: verify_sets.py p file"""
import sys, numpy as np
def coords(p):
    i = np.arange(p*p+p+1)
    v = np.zeros((len(i), 3), dtype=np.int64)
    a = i < p*p; v[a,0] = i[a]//p; v[a,1] = i[a]%p; v[a,2] = 1
    b = (i >= p*p) & (i < p*p+p); v[b,0] = i[b]-p*p; v[b,1] = 1
    v[-1] = (1,0,0)
    return v
p = int(sys.argv[1]); S = np.loadtxt(sys.argv[2], dtype=np.int64, ndmin=1)
V = coords(p); P = V[S]                      # |S| x 3
load = np.zeros(len(V), dtype=np.int64)
for st in range(0, len(V), 4096):
    D = (V[st:st+4096] @ P.T) % p             # lines x points
    load[st:st+4096] = (D == 0).sum(axis=1)
print(f"p={p} size={len(S)} distinct={len(set(S.tolist()))} maxload={load.max()} external={(load==0).sum()} N={len(V)}")
