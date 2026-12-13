#!/usr/bin/env python3
"""Projective equivalence classes among F21-ansatz witnesses at one prime (wave-50 deepen).  Own code.
For each file: profile classes (sorted loads of the lines through each point of S).  If the fundamental triangle is
a union of profile classes in both A and B, every collineation A -> B maps triangle to triangle, hence is monomial
(p prime), and A ~ B iff some of the 6 (p-1)^2 monomial maps sends A onto B.  Also prints |Stab(S) cap monomial|.
usage: equiv.py p file1 file2 ..."""
import sys, itertools
from collections import Counter
p = int(sys.argv[1]); files = sys.argv[2:]
def nrm(v):
    for x in v:
        if x % p: i = pow(x, p - 2, p); return tuple(y * i % p for y in v)
def load(fn): return sorted({nrm([int(t) for t in l.split()]) for l in open(fn) if l.strip() and not l.startswith('#')})
lines = [(1, b, c) for b in range(p) for c in range(p)] + [(0, 1, c) for c in range(p)] + [(0, 0, 1)]
TRI = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
def profile_ok(S):
    Ss = set(S)
    ld = {}
    for L in lines: ld[L] = sum(1 for X in S if (L[0] * X[0] + L[1] * X[1] + L[2] * X[2]) % p == 0)
    pr = {X: tuple(sorted(ld[L] for L in lines if (L[0] * X[0] + L[1] * X[1] + L[2] * X[2]) % p == 0)) for X in S}
    tp = {pr[T] for T in TRI if T in Ss}
    return all(T in Ss for T in TRI) and {X for X in S if pr[X] in tp} == set(TRI), sorted(Counter(pr.values()).values())
def maps(A, Bs):
    n = 0
    for pi in itertools.permutations(range(3)):
        for a in range(1, p):
            for b in range(1, p):
                co = (a, b, 1); ok = True
                for X in A:
                    Y = [0, 0, 0]
                    for i in range(3): Y[pi[i]] = co[i] * X[i] % p
                    if nrm(Y) not in Bs: ok = False; break
                if ok: n += 1
    return n
Ss = [load(f) for f in files]
info = [profile_ok(S) for S in Ss]
for f, S, (ok, cl) in zip(files, Ss, info):
    print(f'{f.split("/")[-1]} |S|={len(S)} triangle_unique_class={ok} nclasses={len(cl)} |Stab_mono|={maps(S, set(S))}')
cls = []
for i, S in enumerate(Ss):
    for c in cls:
        j = c[0]
        if len(Ss[j]) == len(S) and info[i][0] and info[j][0] and maps(S, set(Ss[j])) > 0: c.append(i); break
    else: cls.append([i])
print(f'p={p} witnesses={len(Ss)} equivalence classes={len(cls)} sizes={[len(c) for c in cls]}')
