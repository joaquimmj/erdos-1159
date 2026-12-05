#!/usr/bin/env python3
"""Input of tomo14 / tomo14b for case 8-27 (k = 8, s = 27), t4 = 39 of PG(2,13) (DISPATCH.md). Stdlib only.
Frame: L_inf = the 3-secant l through a point P0 of type (5,0,1,8); P0 -> vertical (13), the two other S-points of l
-> slopes 0, 1; slopes 2..12 are the 11 points of l outside S. Tags = point types; the tag multiset of the 14 points
of l must be one allowed by (E3) on l. Normalisation: vertical AGL-min (n1 = 13), slope 2 translate-min (n2 = 2)."""
import itertools
p, k, s, t4 = 13, 8, 27, 39; N = p * p + p + 1
# spectrum from the three count identities (ENCODING.md section 1), t4 given
ts = [(N - t4 - t2 - t3, t2, t3, t4) for t2 in range(N) for t3 in range(N)
      if N - t4 - t2 - t3 >= 0 and (N - t4 - t2 - t3) + 2*t2 + 3*t3 + 4*t4 == (p+1)*s and 2*t2 + 6*t3 + 12*t4 == s*(s-1)]
assert ts == [(105, 0, 39, 39)], ts
t = ts[0]
# point types (v1..v4): (E0), v4 <= k and v1 >= 1 on S (minimality), v2 = 0 (no 2-secants: t2 = 0)
V = [v for v in itertools.product(range(p + 2), repeat=4) if sum(v) == p + 1]
TS = [v for v in V if v[0] >= 1 and v[3] <= k and v[1] + 2*v[2] + 3*v[3] == s - 1 and v[1] == 0]
TO = [v for v in V if v[0] + 2*v[1] + 3*v[2] + 4*v[3] == s and v[1] == 0]
assert TS == [(1, 0, 13, 0), (2, 0, 10, 2), (3, 0, 7, 4), (4, 0, 4, 6), (5, 0, 1, 8)]
assert TO == [(8, 0, 5, 1), (9, 0, 2, 3)]
assert [v for v in TS if v[3] == k] == [(5, 0, 1, 8)]          # P0 (v4(P0) = k) has this type: exactly one 3-secant
i = 3; target = [t[j] + p * (j == i - 1) for j in range(4)]   # (E3) on the 3-secant l
TS = [v for v in TS if v[i-1] >= 1]; TO = [v for v in TO if v[i-1] >= 1]
P0 = (5, 0, 1, 8)
MS = []
for cs in itertools.combinations_with_replacement(TS, 2):      # the two S-points of l besides P0
    for co in itertools.combinations_with_replacement(TO, 11):
        tot = [P0[j] + sum(v[j] for v in cs + co) for j in range(4)]
        if tot == target: MS.append((P0,) + cs + co)
TAGS = sorted({v for m in MS for v in m[:3]}) + sorted({v for m in MS for v in m[3:]})
assert len(MS) == 15, len(MS)
def pencil(b, v):          # A-size counts (sizes 0..4) of the 13 lines through a point of type v, other than l
    v = list(v); v[i-1] -= 1; c = [0] * 5
    for j in range(4): c[j + 1 - b] += v[j]
    return c
S_T = sorted({v for m in MS for v in m[1:3]}); O_T = sorted({v for m in MS for v in m[3:]})
assert O_T == [(8, 0, 5, 1), (9, 0, 2, 3)]
print(p, s - i, len(TAGS))
for d in range(p + 1):
    lst = [P0] if d == 13 else S_T if d in (0, 1) else O_T
    b = int(d in (13, 0, 1)); print(len(lst))
    for v in lst: print(TAGS.index(v), *pencil(b, v))
print(len(MS))
for m in MS: print(*[m.count(v) for v in TAGS])
print(13, 2)
