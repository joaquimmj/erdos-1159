"""Independent re-derivation (stdlib only, integers) of every numerical step of the written argument that excludes the
single level-2 survivor of case 7-24 with t4 = 38 (paper, proof of Prop. A724), written from the definitions, without
importing any repository module.
Setting: S minimal cap-4 blocking set of PG(2,p), p = 13, |S| = s = 24, every point of S on <= k = 7 four-secants and some
point on exactly 7; t_i = number of i-secants; a point P has type v(P) = (v1,v2,v3,v4), v_i = number of i-secants on P.
Checks:
 (0) the spectrum t = (115,21,9,38) is the unique solution of the standard equations for (s, t4) = (24, 38);
 (1) every type in the survivor is admissible (sum v = p+1; S-point: v2+2v3+3v4 = s-1, v4 <= k; outside point:
     v1+2v2+3v3+4v4 = s), and some S-point has v4 = k;
 (2) the survivor satisfies all level-one equations (E1)/(E2): point counts, flag counts sum_P v_i(P) = (p+1) t_i and
     sum_{P in S} v_i(P) = i t_i, and pair counts sum_P C(v_i(P),2) = C(t_i,2), sum_P v_i(P) v_j(P) = t_i t_j (i < j);
 (3) Lemma P(P1) (Blokhuis-Brouwer): v1(P) >= 2p+1-s = 3 for every P in S; the survivor has S-points violating it;
 (4) the root bound (RB): x_(10,1,0,3) <= T t2; the survivor has 63 triple points = 3 t2 (allowed for T = 3) > 2 t2 = 42
     (excluded for T = 2, Proposition tmax(a)).
Prints the numbers and SURVIVOR-EXCLUDED if (3) and (4) both exclude it."""
from math import comb
p, s, k, t4 = 13, 24, 7, 38
N = p*p + p + 1
sols = []
for t3 in range(N+1):
    for t2 in range(N+1):
        t1 = N - t2 - t3 - t4
        if t1 < 0: continue
        if t1 + 2*t2 + 3*t3 + 4*t4 == (p+1)*s and 2*t2 + 6*t3 + 12*t4 == s*(s-1): sols.append((t1, t2, t3, t4))
assert len(sols) == 1, sols
t = sols[0]; print('(0) spectrum t =', t)
SURV = [(1, (1, 7, 2, 4), 1), (1, (2, 5, 3, 4), 2), (1, (4, 2, 3, 5), 2), (1, (5, 1, 2, 6), 3), (1, (5, 2, 0, 7), 9),
        (1, (6, 0, 1, 7), 7),
        (0, (8, 4, 0, 2), 16), (0, (9, 1, 3, 1), 1), (0, (9, 2, 1, 2), 62), (0, (10, 0, 2, 2), 17), (0, (10, 1, 0, 3), 63)]
for inS, v, n in SURV:
    assert sum(v) == p+1 and n > 0
    if inS: assert v[0] >= 1 and v[1] + 2*v[2] + 3*v[3] == s-1 and v[3] <= k
    else: assert v[0] + 2*v[1] + 3*v[2] + 4*v[3] == s
assert any(inS and v[3] == k for inS, v, n in SURV)
print('(1) 11 types admissible; S-points with v4 = k = 7:', sum(n for inS, v, n in SURV if inS and v[3] == k))
nS = sum(n for inS, v, n in SURV if inS); nO = sum(n for inS, v, n in SURV if not inS)
assert (nS, nO) == (s, N - s)
eq = 2
for i in range(4):
    assert sum(n*v[i] for _, v, n in SURV) == (p+1)*t[i]
    assert sum(n*v[i] for inS, v, n in SURV if inS) == (i+1)*t[i]
    eq += 2
    for j in range(i, 4):
        if i == j: assert sum(n*comb(v[i], 2) for _, v, n in SURV) == comb(t[i], 2)
        else: assert sum(n*v[i]*v[j] for _, v, n in SURV) == t[i]*t[j]
        eq += 1
print(f'(2) {nS} points on S, {nO} outside; all {eq} level-one equations hold; sum_S v4 =',
      sum(n*v[3] for inS, v, n in SURV if inS), '= 4 t4 =', 4*t4, '; sum_P v2 =', sum(n*v[1] for _, v, n in SURV), '= 14 t2')
bb = 2*p + 1 - s
bad = [(v, n) for inS, v, n in SURV if inS and v[0] < bb]
print(f'(3) Lemma P(P1): v1 >= 2p+1-s = {bb} on S; violated by', bad, f'({sum(n for v, n in bad)} points)')
xtr = sum(n for inS, v, n in SURV if not inS and v == (10, 1, 0, 3))
print(f'(4) triple points x_(10,1,0,3) = {xtr}; 3 t2 = {3*t[1]}, 2 t2 = {2*t[1]}; RB with T=3 holds: {xtr <= 3*t[1]}; RB with T=2 holds: {xtr <= 2*t[1]}')
assert bad and xtr <= 3*t[1] and xtr > 2*t[1]
print('SURVIVOR-EXCLUDED by (P1) and, independently, by (RB) with T = 2')
