import sys, math, itertools, numpy as np
from sdp3 import Model
from orbits import orbit_size
from algebra import blockdiag
def pseudo_moments(m, s, lam_weights=None):
    """moments of a pseudo (1,4)-set of size s (real), blocks distributed over lambda-classes ~ class sizes."""
    q = m.p; N = m.N
    t4 = s*(s-1)/12
    L0 = sorted(m.pl.lines[0])
    cls = {}
    for C in itertools.combinations(L0, 4):
        k = m.cn(C); cls[k] = cls.get(k, 0) + 1
    tot4 = sum(cls.values())
    y = {}
    y[m.cn([])] = 1.0
    y[m.cn([0])] = s/N
    y[m.cn([0,1])] = (s*(s-1)/2)/(N*(N-1)/2)
    ntri = N*(N-1)*(N-q-1)/6; ncol = N*math.comb(q+1,3)
    y[m.cn([L0[0],L0[1],L0[2]])] = 4*t4/ncol
    c = next(x for x in range(N) if m.pl.det3(L0[0],L0[1],x))
    y[m.cn([L0[0],L0[1],c])] = (math.comb(s,3) if False else s*(s-1)*(s-2)/6 - 4*t4)/ntri
    T31 = frozenset([L0[0],L0[1],L0[2],c])
    y[m.cn(T31)] = (4*t4*(s-4))/orbit_size(m, T31)
    Qset = next(frozenset(f) for f in itertools.combinations(range(N),4) if m.cn(f)[0]=='F')
    nQ = s*(s-1)*(s-2)*(s-3)/24 - t4 - 4*t4*(s-4)
    y[m.cn(Qset)] = nQ/orbit_size(m, Qset)
    for k, n in cls.items():
        w = n/tot4 if lam_weights is None else lam_weights[k]
        y[k] = t4*w/(N*n)   # t4*w blocks in class k; # sets of class k in plane = N*n
    return y
if __name__ == '__main__':
    for p in map(int, sys.argv[1:]):
        m = Model(p, pair_anchor=True, verbose=False)
        q = p
        for sgn in (-1, 1):
            s = ((4*q+5) + sgn*math.sqrt(24*q+9))/2
            y = pseudo_moments(m, s)
            val = lambda e: sum(c*y.get(k, np.nan) for k, c in e.items())
            out = []
            for name, ents, Ls, Us in m.psd:
                Mx = sum(val(e)*Li for e, Li in zip(ents, Ls)); Mx = (Mx+Mx.T)/2
                out.append((name, round(min(np.linalg.eigvalsh(U.T@Mx@U).min() for U in Us), 8)))
            lin = min(val(e) for e in m.lin_ge if e); eq = max(abs(val(e)) for e in m.lin_eq if e)
            print(p, 's=%.4f' % s, 'minlin %.2e' % lin, 'eq %.1e' % eq, out)
