"""Exact (integer, brute-force) checks of the facts used for case 6-24 of PG(2,13) (k = 6, s = 24), see NOTE624.md.
Only the count identities and (E0)-(E3) of results/counting/NOTE.md are used (all double counting), plus v4 <= k = 6 on S."""
p, s, k, N = 13, 24, 6, 183
def tvec(t4):
    out = []
    for t3 in range(N + 1):
        r = s*(s-1) - 6*t3 - 12*t4
        if r < 0 or r % 2: continue
        t2 = r // 2; t1 = N - t2 - t3 - t4
        if t1 >= 0 and t1 + 2*t2 + 3*t3 + 4*t4 == (p+1)*s: out.append((t1, t2, t3, t4))
    return out
# F1: deficit. sum_{P in S} v4 = 4 t4 (E1) and v4 <= 6  =>  sum (6 - v4) = 144 - 4 t4; t4 = 36 <=> all v4 = 6; t4 = 35 <=> deficit 4
assert 4*36 == k*s and 4*35 == k*s - 4
# F2: types with v4 = 6 (E0: sum v = 14, v2 + 2 v3 + 3 v4 = 23, v1 >= 1)
T6 = [(v1, v2, v3, 6) for v1 in range(15) for v2 in range(15) for v3 in range(15) if v1 >= 1 and v1+v2+v3 == 8 and v2 + 2*v3 == 5]
assert T6 == [(3, 5, 0, 6), (4, 3, 1, 6), (5, 1, 2, 6)], T6
# F3: t4 = 36 => t = (117,15,15,36), and (E1) sum v2 = 2 t2, sum v3 = 3 t3 give exactly two S-type vectors (a,b,c)
assert tvec(36) == [(117, 15, 15, 36)]
sol = [(a, b, c) for a in range(25) for b in range(25) for c in range(25) if a+b+c == 24 and 5*a+3*b+c == 30 and b+2*c == 45 and 3*a+4*b+5*c == 117]
assert sol == [(0, 3, 21), (1, 1, 22)], sol
# F4: outside points when t4 = 36: v2 + 2 v3 + 3 v4 = 10 (E0), so v4 <= 3; n_j = #outside with v4 = j:
# sum n_j = 159, sum j n_j = 14*36 - 144 = 360, sum C(j,2) n_j = C(36,2) - 24*C(6,2) = 270  (E1, E2)
ns = [(n0, n1, n2, n3) for n3 in range(160) for n2 in range(160) for n1 in range(160) for n0 in [159-n1-n2-n3]
      if n0 >= 0 and n1 + 2*n2 + 3*n3 == 360 and n2 + 3*n3 == 270]
assert min(x[3] for x in ns) == 60 and max(x[3] for x in ns) == 69
OUT3 = [(v1, v2, v3, 3) for v1 in range(15) for v2 in range(15) for v3 in range(15) if v1+v2+v3 == 11 and v2 + 2*v3 == 1]
assert OUT3 == [(10, 1, 0, 3)]
# F5: (E3) on a 4-secant: sum_{Q on l} v4(Q) = t4 + p = 49, S-part 24 => its 10 outside points have v4 in 1..3 summing to 25
a = [(a1, a2, a3) for a1 in range(11) for a2 in range(11) for a3 in range(11) if a1+a2+a3 == 10 and a1 + 2*a2 + 3*a3 == 25]
assert min(x[2] for x in a) == 5 and max(x[2] for x in a) == 7
print('F1-F5 verified: t4=36 <=> all v4=6; (a,b,c) in', sol, '; 60 <= n3 <= 69 points of type (10,1,0,3); 5..7 of them on every 4-secant')
