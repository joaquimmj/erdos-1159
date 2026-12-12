import sympy as sp, itertools
q, s = sp.symbols('q s', positive=True)
N = q**2+q+1
K = s*(s-1)/N
Y = {}
Y['0'] = sp.Integer(1); Y['1'] = s/N; Y['2'] = K/(N-1)
Y['3c'] = 2*K/((q+1)*q*(q-1)); Y['3t'] = K*(s-4)/((N-1)*q**2)
Y['4c'] = 2*K/((q+1)*q*(q-1)*(q-2)); Y['T31'] = 2*K*(s-4)/((q+1)*q*(q-1)*q**2)
Y['Q'] = K*(s-4)*(s-9)/((N-1)*q**2*(q-1)**2)
rel = s**2 - (4*q+5)*s + 4*N
def reduce(expr):
    num, den = sp.fraction(sp.together(expr))
    return sp.factor(sp.rem(sp.expand(num), rel, s)), sp.factor(den)
# line-local: P(S cap L = A), |A|=k: sum_{j} (-1)^j C(q+1-k, j) y_{k+j}
col = ['0','1','2','3c','4c']
for k in range(5):
    e = sum((-1)**j*sp.binomial(q+1-k, j)*Y[col[k+j]] for j in range(0, 5-k))
    print('line-local |A|=%d:' % k, reduce(e))
# SA on configurations: describe each 4-set type by the types of its subsets
def subtypes(kind):
    # returns function T subset -> type label for points 0..3
    def f(T):
        T = tuple(sorted(T)); n = len(T)
        if n <= 2: return str(n)
        if kind == '4c': return {3:'3c',4:'4c'}[n]
        if kind == 'Q': return {3:'3t',4:'Q'}[n]
        if kind == 'T31':  # points 0,1,2 collinear, 3 off
            if n == 4: return 'T31'
            return '3c' if T == (0,1,2) else '3t'
    return f
res = []
for kind in ['4c', 'T31', 'Q']:
    f = subtypes(kind)
    for r in range(5):
        for T in itertools.combinations(range(4), r):
            rest = [x for x in range(4) if x not in T]
            e = sum((-1)**len(C)*Y[f(T+C)] for m in range(len(rest)+1) for C in itertools.combinations(rest, m))
            res.append((kind, T, e))
for kind, T, e in res:
    print(kind, T, reduce(e))
