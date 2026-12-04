"""Theorem (q=19, case k=9 s=36 of gen_cube.py 19 --list): impossible. Written proof; this script re-checks each step.
S minimal cap-4 blocking set of PG(2,19), |S|=36, every S-point on <= 9 four-secants (k=9). N=381.
0. 4 t4 = sum_{P in S} v4(P) <= 9*36 = 324, so t4 <= 81; certs_p19.json excludes t4 = 79, 80 for this case
   (verify_out_p19.txt: 'k=9 s=36: open, t4 in [81]'). So t4 = 81 and the standard equations give t = (252,0,48,81).
1. sum_S v4 = 324 = 36*9 with v4 <= 9, so every S-point has v4 = 9. With t2 = 0: v1+v3 = 11, 2 v3 + 3*9 = 35,
   so every S-point has type (7,0,4,9).
2. Outside points: v1+v3+v4 = 20, v1+3v3+4v4 = 36  =>  2 v3 + 3 v4 = 16  =>  (v3,v4) in {(8,0),(5,2),(2,4)};
   counts a, b, c. (E0): a+b+c = 345. (E1): 2b+4c = 20*81 - 36*9 = 1296.
   (E2) for i=j=4: sum_P C(v4,2) = C(81,2) = 3240 = 36*C(9,2) + b*C(2,2) + c*C(4,2) = 1296 + b + 6c.
   So b + 6c = 1944 and b + 2c = 648 give c = 324, b = 0, a = 21.
3. (E3) on a 3-secant l (t3 = 48 > 0): sum_{Q in l} v4(Q) = t4 = 81 (l is not a 4-secant). Its 3 S-points give 27,
   its 17 outside points have v4 in {0,4} (b = 0), so 54 = 4m: impossible. QED"""
from itertools import product
from math import comb
p, N, s, k = 19, 381, 36, 9
assert 'k=9 s=36: open, t4 in [81]' in open('verify_out_p19.txt').read()
t4 = 81
# step 0 (direct solve of the 3 standard equations for t1,t2,t3)
sol = [(N-t2-t3-t4, t2, t3) for t3 in range(N) for t2 in range(N) if 2*t2+6*t3+12*t4 == s*(s-1)
       and (N-t2-t3-t4) >= 0 and (N-t2-t3-t4)+2*t2+3*t3+4*t4 == (p+1)*s]
assert sol == [(252, 0, 48)], sol
t = (252, 0, 48, 81)
# step 1
Stypes = [v for v in product(range(p+2), repeat=4) if sum(v) == p+1 and v[0] >= 1 and v[1]+2*v[2]+3*v[3] == s-1
          and v[3] == k and (t[1] > 0 or v[1] == 0)]
assert Stypes == [(7, 0, 4, 9)], Stypes
# step 2
Otypes = [v for v in product(range(p+2), repeat=4) if sum(v) == p+1 and v[0]+2*v[1]+3*v[2]+4*v[3] == s and v[1] == 0]
assert sorted((v[2], v[3]) for v in Otypes) == [(2, 4), (5, 2), (8, 0)]
abc = [(a, b, c) for a in range(N) for b in range(N) for c in [N-s-a-b] if c >= 0
       and 2*b+4*c == (p+1)*t4 - s*k and s*comb(k, 2) + b + 6*c == comb(t4, 2)]
assert abc == [(21, 0, 324)], abc
# step 3: outside v4 values in {0,4}; need 17 of them summing to t4 - 3k = 54
assert not any(4*m == t4 - 3*k for m in range(p+1-3+1))
print('k=9 s=36 (q=19): all steps check; case impossible')
