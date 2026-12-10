import sympy as sp, pickle, itertools
q_, s_ = sp.symbols('q s', positive=True)
Km = pickle.load(open('Kchi.pkl','rb'))
Km = Km.applyfunc(lambda e: sp.expand_func(e))
# degree bound: get total numerator degree in q of a minor (generic) via one symbolic together on k11*k22-k12^2
maxdeg = 0
bad = []
for qq in range(5, 75):
    K = Km.subs(q_, qq).applyfunc(sp.cancel)
    rel = s_**2 - (4*qq+5)*s_ + 4*(qq*qq+qq+1)
    for r in itertools.combinations(range(3), 2):
        for c in itertools.combinations(range(3), 2):
            mn = sp.cancel(K.extract(list(r), list(c)).det())
            num, den = sp.fraction(mn)
            rem = sp.rem(sp.expand(num), rel, s_)
            if rem != 0: bad.append((qq, r, c, rem))
print('nonzero minors:', bad[:5], len(bad))
# degree of numerators as polynomials in q: entries rational in (q,s) of modest degree; report
e = sp.fraction(sp.together(Km[1,1]))[0]
print('deg_q numerator k22 ~', sp.Poly(sp.expand(e), q_).degree(), 'deg_s', sp.Poly(sp.expand(e), s_).degree())
