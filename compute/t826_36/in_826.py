#!/usr/bin/env python3
"""Input of tomo14 / tomo14b for case 8-26 (k = 8, s = 26), t4 = 36 of PG(2,13). Stdlib only. t = (110, 1, 36, 36):
there is exactly one 2-secant l. A point P0 with v4 = 8 has type (5,1,0,8), so l passes through P0.
Frame: L_inf = l, P0 -> vertical (13), the other S-point of l -> slope 0, the 12 outside points -> slopes 1..12.
Tags = point types; tag multiset of the 14 points of l allowed by (E3) on l. Normalisation n1 = 13, n2 = 2."""
import itertools
p, k, s, t4 = 13, 8, 26, 36; N = p * p + p + 1
ts = [(N - t4 - t2 - t3, t2, t3, t4) for t2 in range(N) for t3 in range(N)
      if N - t4 - t2 - t3 >= 0 and (N - t4 - t2 - t3) + 2*t2 + 3*t3 + 4*t4 == (p+1)*s and 2*t2 + 6*t3 + 12*t4 == s*(s-1)]
assert ts == [(110, 1, 36, 36)], ts
t = ts[0]
V = [v for v in itertools.product(range(p + 2), repeat=4) if sum(v) == p + 1]
TS = [v for v in V if v[0] >= 1 and v[3] <= k and v[1] + 2*v[2] + 3*v[3] == s - 1]
TO = [v for v in V if v[0] + 2*v[1] + 3*v[2] + 4*v[3] == s]
assert [v for v in TS if v[3] == k] == [(5, 1, 0, 8)]
P0 = (5, 1, 0, 8); i = 2
target = [t[j] + p * (j == i - 1) - P0[j] for j in range(4)]       # (E3) on l, minus P0
TS = [v for v in TS if v[i-1] >= 1]; TO = [v for v in TO if v[i-1] >= 1]
def rec(lst, j0, n, rem, acc, out):
    if n == 0: out.append(tuple(acc)); return
    for jj in range(j0, len(lst)):
        v = lst[jj]
        if all(v[x] <= rem[x] for x in range(4)): rec(lst, jj, n - 1, [rem[x] - v[x] for x in range(4)], acc + [v], out)
MS = []
for q in TS:
    rem = [target[x] - q[x] for x in range(4)]; oo = []
    if all(x >= 0 for x in rem): rec(TO, 0, 12, rem, [], oo)
    MS += [(P0, q) + co for co in oo if [sum(v[x] for v in co) for x in range(4)] == rem]
assert all(v[1] == 1 for m in MS for v in m)        # sum over l of v2 = t2 + 13 = 14 with v2 >= 1: all equal 1
S_T = sorted({m[1] for m in MS}); O_T = sorted({v for m in MS for v in m[2:]})
TAGS = sorted(set(S_T) | {P0}) + O_T
def pencil(b, v):
    v = list(v); v[i-1] -= 1; c = [0] * 5
    for j in range(4): c[j + 1 - b] += v[j]
    return c
print(p, s - i, len(TAGS))
for d in range(p + 1):
    lst = [P0] if d == 13 else S_T if d == 0 else O_T
    b = int(d in (13, 0)); print(len(lst))
    for v in lst: print(TAGS.index(v), *pencil(b, v))
print(len(MS))
for m in MS: print(*[m.count(v) for v in TAGS])
print(13, 2)
