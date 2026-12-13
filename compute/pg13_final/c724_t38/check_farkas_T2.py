"""Second, independent exact checker (stdlib only, Fraction; no repository code imported) for the level-one Farkas
certificate in T2_p13_k7_s24_t38.json (case 7-24, root bound (RB) with T = 2; written for t4 = 38, accepts any t4 of case 7-24 in the file).
Claim: there is no real vector x >= 0 indexed by the admissible point types with
  (E1)  #points in S = s, #points outside = N - s, for i = 1..4: sum_P v_i(P) = (p+1) t_i, sum_{P in S} v_i(P) = i t_i,
  (E2)  sum_P C(v_i(P),2) = C(t_i,2), sum_P v_i(P) v_j(P) = t_i t_j (i < j),
  box   x_a <= s for S-types, x_a <= N - s for outside types, and x_(10,1,0,3) <= 2 t2 = 42 (outside type),
because the multipliers y of the file give w = sum_r y_r A_r with max_{box} w.x < y.b.  (The verifier of the repository
first tightens the box by propagation; this checker uses the plain box above, so it needs no propagation.)
Types are rebuilt from the definitions: S-type (1,v): v1 >= 1, sum v = p+1, v2+2v3+3v4 = s-1, v4 <= k;
outside type (0,v): sum v = p+1, v1+2v2+3v3+4v4 = s.  The file's equation order is: [in S, outside,
(sum v1, sum_S v1), ..., (sum v4, sum_S v4), then pairs (i,j), i <= j, lexicographic]; checked against its type list.
usage: python3 check_farkas_T2.py T2_p13_k7_s24_t38.json"""
import sys, json, itertools
from fractions import Fraction as F
from math import comb
D = json.load(open(sys.argv[1]))
p, k, s = 13, 7, 24; N = p*p + p + 1; TR = (10, 1, 0, 3); T = 2
t4 = D['t'][3]
sols = [(N - t2 - t3 - t4, t2, t3, t4) for t3 in range(N+1) for t2 in range(N+1) if N - t2 - t3 - t4 >= 0 and
        (N - t2 - t3 - t4) + 2*t2 + 3*t3 + 4*t4 == (p+1)*s and 2*t2 + 6*t3 + 12*t4 == s*(s-1)]
assert len(sols) == 1; t = sols[0]; t2 = t[1]
assert (D['p'], D['k'], D['s'], tuple(D['t'])) == (p, k, s, t) and D['t4box'] == T*t[1]
types = []
for v in itertools.product(range(p+2), repeat=4):
    if sum(v) != p+1: continue
    if v[0] >= 1 and v[1] + 2*v[2] + 3*v[3] == s-1 and v[3] <= k: types.append((1, v))
for v in itertools.product(range(p+2), repeat=4):
    if sum(v) == p+1 and v[0] + 2*v[1] + 3*v[2] + 4*v[3] == s: types.append((0, v))
assert sorted(types) == sorted((a, tuple(v)) for a, v in D['types']), 'type list'
eqs = [('S', lambda a, v: a, s), ('O', lambda a, v: 1-a, N-s)]
for i in range(4):
    eqs.append((f'flag{i+1}', lambda a, v, i=i: v[i], (p+1)*t[i]))
    eqs.append((f'flagS{i+1}', lambda a, v, i=i: a*v[i], (i+1)*t[i]))
for i in range(4):
    for j in range(i, 4):
        if i == j: eqs.append((f'pair{i+1}{i+1}', lambda a, v, i=i: comb(v[i], 2), comb(t[i], 2)))
        else: eqs.append((f'pair{i+1}{j+1}', lambda a, v, i=i, j=j: v[i]*v[j], t[i]*t[j]))
y, z = D['tree']['f']; y = [F(c) for c in y]; assert F(z) == 0 and len(y) == len(eqs) == 20
assert D['presolve'] == [] and D['xs'] == []
yb = sum(yr*b for yr, (_, _, b) in zip(y, eqs))
mx = F(0)
for a, v in types:
    w = sum(yr*f(a, v) for yr, (_, f, _) in zip(y, eqs))
    hi = (s if a else (T*t[1] if v == TR else N - s))
    if w > 0: mx += w*hi
print(f'{len(types)} types ({sum(a for a, _ in types)} S-types), 20 equations; y.b = {yb} = {float(yb):.6f}; '
      f'max over box of w.x = {mx} = {float(mx):.6f}')
assert mx < yb
print(f'FARKAS-OK: level one has no real solution in the box with x_(10,1,0,3) <= 2 t2 = {2*t[1]}; case (7,24,{t4}) impossible, t = {t}')
