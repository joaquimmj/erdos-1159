import sympy as sp, pickle, math, numpy as np, itertools, sys
from sdp3 import Model
from pseudo14 import pseudo_moments
q_, s_ = sp.symbols('q s', positive=True)
Km = pickle.load(open('Kchi.pkl','rb'))
for p in map(int, sys.argv[1:]):
    m = Model(p, pair_anchor=False, line_point=False, verbose=False)
    pl = m.pl; N = pl.N
    for sg in (-1, 1):
        ss = ((4*p+5) + sg*math.sqrt(24*p+9))/2
        y = pseudo_moments(m, ss)
        F = np.zeros(N); F[3] = 1; F[2*p+5] = -1
        BF = np.array([sum(F[z] for z in pl.lines[l]) for l in range(N)])
        u = [{}, {}, {}]
        for x in range(N):
            if F[x]: u[0][frozenset([x])] = F[x]
        for a, b in itertools.combinations(range(N), 2):
            v2 = F[a] + F[b]; v3 = BF[pl.lineAB(a, b)]
            if v2: u[1][frozenset([a, b])] = v2
            if v3: u[2][frozenset([a, b])] = v3
        Kn = np.zeros((3, 3))
        for i in range(3):
            for j in range(3):
                Kn[i, j] = sum(ci*cj*y[m.cn(I | J)] for I, ci in u[i].items() for J, cj in u[j].items())
        Kn /= F @ F
        Kf = sp.matrix2numpy(Km.subs({q_: p, s_: ss}), dtype=float)
        print(p, round(ss, 3), 'max |explicit - formula| =', np.abs(Kn - Kf).max(), 'scale', np.abs(Kf).max())
