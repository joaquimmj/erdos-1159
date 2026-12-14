"""Numerical check (stdlib only) of the short written proof that excludes t4 = 38 at s = 24 (proposed text:
c724_t38_snippet.tex).  For a point P put f(P) = v1(P)(v1(P) - 1 - 2 v2(P) - 5 v3(P)).  By (E2),
   sum_P f(P) = t1(t1-1) - 2 t1 t2 - 5 t1 t3 =: R(t).
Claims checked here by enumerating ALL point types at p = 13, s = 24 (no bound on v4, so for every k):
 (i)  f <= 0 on every type of a point of S (v1 >= 1, sum v = 14, v2 + 2v3 + 3v4 = 23);
 (ii) on points outside S (sum v = 14, v1 + 2v2 + 3v3 + 4v4 = 24) f > 0 only for the triple type (10,1,0,3), f = 70;
 (iii) closed forms: on S, f = v1 * 8(2 - v2 - 2v3)/3; outside, f = v1 (29 - 8 v2 - 16 v3)/3.
Hence 70 x_tr >= R(t).  For every spectrum t of s = 24 it prints R(t), the bound ceil(R/70) and 2 t2 (root bound (RB)
with T = 2), and says whether R > 70 * 2 t2 (then (RB) with T = 2 is violated: the spectrum is impossible)."""
import itertools
p, s = 13, 24; N = p*p + p + 1
def f(v): return v[0]*(v[0] - 1 - 2*v[1] - 5*v[2])
ST = [v for v in itertools.product(range(p+2), repeat=4) if sum(v) == p+1 and v[0] >= 1 and v[1] + 2*v[2] + 3*v[3] == s-1]
OT = [v for v in itertools.product(range(p+2), repeat=4) if sum(v) == p+1 and v[0] + 2*v[1] + 3*v[2] + 4*v[3] == s]
assert all(f(v) <= 0 for v in ST) and all(3*f(v) == v[0]*8*(2 - v[1] - 2*v[2]) for v in ST)
assert [v for v in OT if f(v) > 0] == [(10, 1, 0, 3)] and f((10, 1, 0, 3)) == 70
assert all(3*f(v) == v[0]*(29 - 8*v[1] - 16*v[2]) for v in OT)
print(f'(i)-(iii) OK: {len(ST)} S-types (all f <= 0, max {max(f(v) for v in ST)}), {len(OT)} outside types, f > 0 only on (10,1,0,3), f = 70')
for t4 in range(N+1):
    for t3 in range(N+1):
        r2 = s*(s-1) - 6*t3 - 12*t4
        if r2 < 0 or r2 % 2: continue
        t2 = r2 // 2; t1 = N - t2 - t3 - t4
        if t1 < 0 or t1 + 2*t2 + 3*t3 + 4*t4 != (p+1)*s: continue
        R = t1*(t1-1) - 2*t1*t2 - 5*t1*t3
        lb = -(-R // 70) if R > 0 else 0
        print(f't = {(t1, t2, t3, t4)}: R = {R}, x_tr >= {lb}, 2 t2 = {2*t2}: ' + ('EXCLUDED by (RB) with T = 2' if R > 70*2*t2 else 'not excluded by this inequality'))
