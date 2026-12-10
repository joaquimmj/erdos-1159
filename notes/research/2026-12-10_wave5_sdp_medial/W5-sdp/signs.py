import sympy as sp, itertools, math
q, s = sp.symbols('q s', positive=True)
exec(open('sa_sym.py').read().split("rel = ")[0])  # Y definitions
Y = {k: sp.expand_func(v) for k, v in Y.items()}
rel = s**2 - (4*q+5)*s + 4*N
D = 24*q + 9
def linform(expr):
    num, den = sp.fraction(sp.together(sp.expand_func(expr)))
    num = sp.rem(sp.expand(num), rel, s)
    a = sp.expand(num).coeff(s, 0); b = sp.expand(num).coeff(s, 1)
    return sp.expand(a), sp.expand(b), sp.factor(den)
def nonneg_all_q(expr, q0=7, label=''):
    a, b, den = linform(expr)
    out = []
    for sg in (-1, 1):
        c0 = sp.expand(a + b*(4*q+5)/2); c1 = sp.expand(sg*b/2)
        polys = [p for p in [c0, c1, sp.expand(c0**2 - c1**2*D)] if p != 0]
        roots = [0]
        for p in polys:
            P = sp.Poly(p, q)
            if P.degree() > 0:
                roots += [float(r) for r in P.real_roots()]
        Q = max(q0, math.ceil(max(roots)) + 1)
        bad = []
        # constant-sign region q >= Q: test at Q (and large) ; plus integers in [q0, Q]
        for qq in list(range(q0, Q + 1)) + [Q + 10**6]:
            v = (c0 + c1*sp.sqrt(D)).subs(q, qq)
            dv = den.subs(q, qq)
            val = sp.N(v / dv, 50)
            if val < -sp.Float('1e-40'): bad.append(qq)
            # exact zero check
        out.append((sg, bad, Q))
    return out
if __name__ == '__main__':
    col = ['0','1','2','3c','4c']
    allok = True
    for k in range(5):
        e = sum((-1)**j*sp.binomial(q+1-k, j)*Y[col[k+j]] for j in range(0, 5-k))
        a, b, den = linform(e)
        r = nonneg_all_q(e); print('line-local |A|=%d' % k, 'zero' if (a == 0 and b == 0) else r)
        if k == 0 and not (a == 0 and b == 0): allok = False
    def subtypes(kind):
        def f(T):
            T = tuple(sorted(T)); n = len(T)
            if n <= 2: return str(n)
            if kind == '4c': return {3:'3c',4:'4c'}[n]
            if kind == 'Q': return {3:'3t',4:'Q'}[n]
            if n == 4: return 'T31'
            return '3c' if T == (0,1,2) else '3t'
        return f
    for kind in ['4c', 'T31', 'Q']:
        f = subtypes(kind)
        for r in range(5):
            for T in itertools.combinations(range(4), r):
                rest = [x for x in range(4) if x not in T]
                e = sum((-1)**len(C)*Y[f(T+C)] for m in range(len(rest)+1) for C in itertools.combinations(rest, m))
                res = nonneg_all_q(e)
                bad = [x for x in res if x[1]]
                if bad: allok = False
                print(kind, T, 'OK' if not bad else bad, [x[2] for x in res])
    # smaller SA: types of size 3 and 2 are subsumed (marginals of 4-sets) -- check anyway
    lam2 = Y['2'] - 2*Y['3c'] + Y['4c']
    lam1 = Y['2'] + (q-3)*Y['3c'] - (q-2)*Y['4c'] - (q-1)*Y['3t'] + 2*(q-1)*Y['T31'] - (q-1)*Y['Q']
    for nm, e in [('lam1', lam1), ('lam2', lam2), ('k11', Y['1'] - Y['2'])]:
        res = nonneg_all_q(e); print(nm, res, sp.factor(linform(e)[0]), sp.factor(linform(e)[1]))
    print('ALL OK' if allok else 'SOME FAIL')
