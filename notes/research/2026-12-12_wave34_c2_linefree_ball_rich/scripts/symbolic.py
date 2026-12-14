"""(i) Symbolic re-derivation: richness of P* in U, fold off S, the identity 3|U| = T(p+1)+p+2t2+t3,
and the exact excess range from the moment ('D') identity 2(t2+t3) = 6p-4+5a-a^2."""
import sympy as sp
from common import types, U_range
p, s, v1, v2, v3, v4, t1, t2, t3, t4 = sp.symbols('p s v1 v2 v3 v4 t1 t2 t3 t4')
# point P in S: v1+v2+v3+v4 = p+1, v2+2v3+3v4 = s-1
sol = sp.solve([v1+v2+v3+v4-(p+1), v2+2*v3+3*v4-(s-1)], [v1, v4], dict=True)[0]
rich = sp.simplify((v2+v3+v4).subs(sol))
print('|P* cap U| =', rich, ' ; check (s-1+2v2+v3)/3:', sp.simplify(rich-(s-1+2*v2+v3)/3) == 0)
# moments
N = p**2+p+1
eqs = [t1+t2+t3+t4-N, t1+2*t2+3*t3+4*t4-s*(p+1), 2*t2+6*t3+12*t4-s*(s-1)]
so = sp.solve(eqs, [t1, t4, t2], dict=True)[0]
Uexpr = sp.expand((t2+t3+t4).subs(so))
T = s-p-1
print('3|U| - (T(p+1)+p+2t2+t3) =', sp.simplify(3*Uexpr-(T*(p+1)+p+2*so[t2]+t3)))
a = sp.symbols('a')
f = sp.expand(so[t2].subs(s, 2*p+a)+t3)
print('f = t2+t3 =', sp.factor(f), ' ; 2f =', sp.expand(2*f))
# excess E = |U| - t(p+1), t = (T + r)/3, r in {0,1,2} with T = s-p-1
for r in range(3):
    E = sp.expand(((T*(p+1)+p+2*(f-t3)+t3)/3 - (T+r)/3*(p+1)).subs(s, 2*p+a))
    print(f'T = -r mod 3 with r={r}: E =', sp.collect(E, t3), ' ; E_max (t3=0) =', sp.expand(E.subs(t3, 0)),
          ' ; E_min (t3=f) =', sp.expand(E.subs(t3, f)))
print()
print('exact table: p, s, a, T mod 3, t, |U| range, E range, 7p/3, richness bound ceil((s-1)/3), 2t-3')
for pp in (11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 101):
    for ss in range(2*pp-2, 2*pp+8):
        r = U_range(pp, ss)
        if r is None: continue
        Umin, Umax, t, Emin, Emax = r
        print(pp, ss, ss-2*pp, (ss-pp-1) % 3, t, (Umin, Umax), (Emin, Emax), round(7*pp/3, 2), -(-(ss-1)//3), 2*t-3)
