import sys,itertools; sys.dont_write_bytecode=True
from ff import *
from math import gcd
S,lines=mlines_prime(load('/home/user/erdos-1159/drafts/barriers_note/witnesses/PG2_5_cap4_9pts.txt'),5)
print(S); print(sorted(sorted(L) for L in lines if len(L)>2))
def det(a,b,c): return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
cand=[]
R=range(-3,4)
for v in itertools.product(R,repeat=3):
    if any(v) and gcd(gcd(v[0],v[1]),v[2])==1 and next(x for x in v if x)>0: cand.append(v)
n=9
def lineof(i,j):
    for L in lines:
        if i in L and j in L: return L
sol=[]
def rec(V):
    if sol: return
    k=len(V)
    if k==n: sol.append(list(V)); return
    for v in cand:
        if v in V: continue
        ok=True
        for i,j in itertools.combinations(range(k),2):
            if (det(V[i],V[j],v)==0)!=(k in lineof(i,j)): ok=False;break
        if ok: V.append(v); rec(V); V.pop()
rec([])
print('rational (integer) realisation:',sol)
