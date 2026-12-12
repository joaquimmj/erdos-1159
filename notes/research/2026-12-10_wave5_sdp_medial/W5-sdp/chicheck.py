import sympy as sp, pickle, math, numpy as np, itertools
from sdp3 import Model
from pseudo14 import pseudo_moments
q_, s_ = sp.symbols('q s', positive=True)
Km = pickle.load(open('Kchi.pkl','rb'))
# rank-1 check symbolically
rel = s_**2 - (4*q_+5)*s_ + 4*(q_**2+q_+1)
ok = True
for (i,j),(k,l) in itertools.combinations([(0,1),(0,2),(1,2)],2): pass
minors = []
for r in itertools.combinations(range(3),2):
    for c in itertools.combinations(range(3),2):
        mnr = sp.together(Km.extract(list(r), list(c)).det())
        num, den = sp.fraction(mnr)
        rem = sp.rem(sp.expand(num), rel, s_)
        minors.append(sp.simplify(rem))
print('2x2 minors mod relation:', set(minors))
print('k11 =', sp.factor(Km[0,0]))
print('trace =', sp.factor(sp.rem(sp.expand(sp.fraction(sp.together(Km.trace()))[0]), rel, s_)), '/', sp.factor(sp.fraction(sp.together(Km.trace()))[1]))
# numeric check of formulas vs explicit vectors at q=7
p = 7
m = Model(p, pair_anchor=False, line_point=False, verbose=False)
L2 = m.L2; pl = m.pl; N = pl.N
ss = ((4*p+5) - math.sqrt(24*p+9))/2
y = pseudo_moments(m, ss)
X = L2.X; n = len(X); pos = {x: i for i, x in enumerate(X)}
M = np.zeros((n, n))
for i, a in enumerate(X):
    for j, b in enumerate(X):
        M[i, j] = y[m.cn(a | b)]
F = np.zeros(N); F[3] = 1; F[40] = -1
u1 = np.zeros(n); u2 = np.zeros(n); u3 = np.zeros(n)
BF = np.array([sum(F[z] for z in pl.lines[l]) for l in range(N)])
for x in range(N): u1[pos[frozenset([x])]] = F[x]
for a, b in itertools.combinations(range(N), 2):
    u2[pos[frozenset([a, b])]] = F[a] + F[b]
    u3[pos[frozenset([a, b])]] = BF[pl.lineAB(a, b)]
U = [u1, u2, u3]
Kn = np.array([[U[i] @ M @ U[j] for j in range(3)] for i in range(3)]) / (F @ F)
Kf = sp.matrix2numpy(Km.subs({q_: p, s_: ss}), dtype=float)
print('explicit\n', Kn, '\nformula\n', Kf)
