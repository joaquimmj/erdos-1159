"""Lemma S (richness = moment stability).  For ANY point set F (|F| = s, line loads x_j) and ANY line set U with
every P in F on >= r lines of U:
    sum_{j in U} (x_j-3)(x_j-4)/6 + (1/6) sum_{j not in U} x_j(x_j-1) = s(s-1)/6 + 2|U| - sum_{j in U} x_j
                                                                  <= B := s(s-1)/6 + 2|U| - s r.
Prints B with |U| = moment maximum and r = ceil((s-1)/3), the asymptotics, and checks the identity on the
(U, F) pairs of the stored real sets (U = lines of load >= 2) and on random sets."""
import random
import sympy as sp
from common import PG, U_range, load_controls
p, a = sp.symbols('p a')
s = 2*p+a; T = s-p-1; f = (6*p-4+5*a-a**2)/2
Umax0 = (T*(p+1)+p+2*f)/3          # t3 = 0, exact formula for |U| (all residues of T)
B = sp.expand(s*(s-1)/6 + 2*Umax0 - s*(s-1)/3)
print('B (r = (s-1)/3, t3 = 0) =', sp.collect(B, p), '   ~', sp.limit(B/p, p, sp.oo), '* p')
print('p s a  B(exact r, exact Umax)  #lines of load>=5 allowed in U <= 3B')
for pp in (11, 13, 17, 19, 23, 41, 101):
    for ss in range(2*pp, 2*pp+6):
        rr = U_range(pp, ss)
        if rr is None: continue
        Umin, Umax, t, Emin, Emax = rr; r = -(-(ss-1)//3)
        Bv = sp.Rational(ss*(ss-1), 6) + 2*Umax - ss*r
        print(pp, ss, ss-2*pp, float(Bv), int(3*Bv))
# identity check
def lhs_rhs(G, F, U):
    Fs = set(F); x = [len(Fs.intersection(l)) for l in G.L]; Us = set(U); s_ = len(F)
    L = sum(sp.Rational((x[j]-3)*(x[j]-4), 6) if j in Us else sp.Rational(x[j]*(x[j]-1), 6) for j in range(G.N))
    R = sp.Rational(s_*(s_-1), 6) + 2*len(U) - sum(x[j] for j in U)
    return L, R
Gs = {}
for q, lab, S in load_controls():
    if q == 27: continue
    G = Gs.setdefault(q, PG(q)); Ss = set(S)
    U = [j for j in range(G.N) if len(Ss.intersection(G.L[j])) >= 2]
    L, R = lhs_rhs(G, S, U)
    assert L == R
G = PG(13); rnd = random.Random(1)
for k in range(20):
    F = rnd.sample(range(G.N), rnd.randint(5, 60)); U = rnd.sample(range(G.N), rnd.randint(0, 150))
    L, R = lhs_rhs(G, F, U); assert L == R
print('identity verified on stored sets (q = 7, 9, 11) and 20 random (F, U) at p = 13')
