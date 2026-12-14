"""(1) union-bound (= Shearer = Kotecky-Preiss on the complete line-dependency graph) threshold C_UB(q);
(2) Lee-Yang zeros of the exact Z_q(C, lambda); (3) exact check of the line-Mobius (configuration) expansion at q=2,3."""
import sys, itertools
from math import comb, log, exp, lgamma
import numpy as np

def binpmf(k, x):
    return [comb(k, j)*x**j*(1-x)**(k-j) for j in range(k+1)]

def CUB(q):
    """smallest C with min_x N*[P(Bin(q+1,x)=0) + P(Bin(q+1,x)>C)] < 1  (x = t/q, t on a grid)"""
    N = q*q+q+1; k = q+1
    def lp(j, x): return lgamma(k+1)-lgamma(j+1)-lgamma(k-j+1)+j*log(x)+(k-j)*log(1-x)
    for C in range(1, k+1):
        best = 1e300
        for t in np.linspace(0.5, 4*log(N), 600):
            x = t/q
            if x >= 1: break
            tail = sum(exp(lp(j, x)) for j in range(C+1, min(k, C+60)+1))
            best = min(best, N*((1-x)**k + tail))
        if best < 1: return C, best
def ub():
    for q in [7, 11, 13, 27, 31, 61, 101, 211, 461, 1009, 1229, 4099, 10007]:
        C, b = CUB(q); print(f'q={q}: C_UB={C} (E#bad lines={b:.3f});  C_UB/ln q={C/log(q):.2f}')

def zeros():
    import glob
    for fn in sorted(glob.glob('out/n_q*_C*.txt')):
        co = {}
        for line in open(fn):
            if line[0] != '#': s, n = map(int, line.split()); co[s] = n
        if not co: continue
        m, M = min(co), max(co)
        poly = [co.get(s, 0) for s in range(M, m-1, -1)]   # Z/lambda^m
        r = np.roots(np.array(poly, dtype=float))
        ang = np.abs(np.angle(r))
        i = np.argmin(ang)
        print(f'{fn}: deg {M-m} (after lambda^{m}); root closest in angle to R_+: {r[i]:.3f} (|arg|={ang[i]:.3f}); min|root|={np.min(np.abs(r)):.3f} max|root|={np.max(np.abs(r)):.3f}; #roots with Re>0: {(r.real>0).sum()}')

def avec(C, kmax):
    # w(m)=1[1<=m<=C] = sum_j a_j binom(m,j)
    return [sum((-1)**(j-i)*comb(j, i)*(1 if 1 <= i <= C else 0) for i in range(j+1)) for j in range(kmax+1)]

def mobius_check(q, C, lam=0.7):
    sys.path.insert(0, '.')
    from plane import plane
    F, pts, LP = plane(q); N = len(LP); k = q+1; a = avec(C, k)
    # brute Z
    Zb = 0.0
    for mask in range(1 << N):
        ok = all(1 <= sum((mask >> P) & 1 for P in L) <= C for L in LP)
        if ok: Zb += lam**bin(mask).count('1')
    # expansion: Z = sum over families (T_L), T_L subset of L, of prod a_{|T_L|} * lam^{|U|} (1+lam)^{N-|U|}
    # done by DP over lines with state = union (bitmask) -> dict
    st = {0: 1.0}
    subs = []
    for L in LP:
        lst = []
        for r in range(0, k+1):
            if a[r] == 0: continue
            for T in itertools.combinations(L, r):
                lst.append((sum(1 << P for P in T), a[r]))
        subs.append(lst)
    for lst in subs:
        new = {}
        for U, v in st.items():
            for m, c in lst:
                key = U | m; new[key] = new.get(key, 0.0) + v*c
        st = new
    Ze = sum(v*lam**bin(U).count('1')*(1+lam)**(N-bin(U).count('1')) for U, v in st.items())
    print(f'q={q} C={C} lam={lam}: brute Z={Zb:.10g}  expansion Z={Ze:.10g}  a_j={a}')

if __name__ == '__main__':
    for a in sys.argv[1:]:
        if a.startswith('mob'):
            _, q, C = a.split(':'); mobius_check(int(q), int(C))
        else: globals()[a]()
