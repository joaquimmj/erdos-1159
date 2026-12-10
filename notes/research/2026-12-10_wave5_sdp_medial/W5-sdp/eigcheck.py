import numpy as np, math, sys
from sdp3 import Model
from pseudo14 import pseudo_moments
from algebra import blockdiag
for p in map(int, sys.argv[1:]):
    m = Model(p, pair_anchor=False, line_point=False, verbose=False)
    q = p; N = m.N
    for sg in (-1, 1):
        s = ((4*q+5) + sg*math.sqrt(24*q+9))/2
        y = pseudo_moments(m, s)
        name, ents, Ls, Us = m.psd[0]
        c = [sum(cf*y[k] for k, cf in e.items()) for e in ents]
        Lc = sum(ci*Li for ci, Li in zip(c, Ls)); Lc = (Lc+Lc.T)/2
        ev = sorted(set(np.round(np.linalg.eigvalsh(Lc), 10)))
        K = s*(s-1)/N
        lam2 = K*(q-3)*(q-4)/((q-1)*(q-2)*q*(q+1))
        lam1 = K*(q-3)*((3*q+2)*(q+2) - s*(q+1))/(q*q*(q-1)*q*(q+1))
        print(p, round(s,3), 'distinct eig', ev, 'lam1 %.10f lam2 %.10f' % (lam1, lam2))
