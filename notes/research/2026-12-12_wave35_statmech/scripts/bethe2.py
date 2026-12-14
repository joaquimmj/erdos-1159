"""Moment-augmented uniform Bethe entropy: line beliefs must reproduce BOTH exact incidence identities
  sum_L |S cap L| = s(q+1),   sum_L binom(|S cap L|,2) = binom(s,2)   (every pair of points on one line).
S_B2(s) = N [ H_C2 - q H(s/N) ],  H_C2 = max entropy on subsets T of a (q+1)-line with 1<=|T|<=C and the two means.
Returns -inf when the two means are infeasible on {1..C} (this is the classical moment obstruction)."""
from math import lgamma, log, exp
import numpy as np
from scipy.optimize import minimize
from bethe import H, lbin

def HC2(k, C, m1, m2):
    Cm = min(C, k); js = np.arange(1, Cm+1); b2 = js*(js-1)/2.0
    if m1 < 1 or m1 > Cm: return -np.inf
    # feasibility: lower hull (consecutive integers), upper chord (1 -> Cm)
    j0 = int(np.floor(m1)); j0 = min(max(j0, 1), Cm-1) if Cm > 1 else 1
    lo = (j0*(j0-1)/2) + (m1-j0)*j0 if Cm > 1 else 0
    hi = (m1-1)/(Cm-1)*Cm*(Cm-1)/2 if Cm > 1 else 0
    if m2 < lo-1e-12 or m2 > hi+1e-12: return -np.inf
    lb = np.array([lbin(k, j) for j in js])
    def f(t):
        a = lb + t[0]*js + t[1]*b2; M = a.max(); w = np.exp(a-M); Z = w.sum()
        val = M + np.log(Z) - t[0]*m1 - t[1]*m2
        p = w/Z
        return val, np.array([(p*js).sum()-m1, (p*b2).sum()-m2])
    r = minimize(f, np.zeros(2), jac=True, method='BFGS', options={'gtol': 1e-10, 'maxiter': 2000})
    return r.fun

def SB2(q, C, s):
    N = q*q+q+1; k = q+1
    return N*(HC2(k, C, s*k/N, s*(s-1)/(2*N)) - q*H(s/N))

def maxB2(q, C):
    N = q*q+q+1; best = (-np.inf, None); step = max(1, q//300)
    for s in range(q, min(N-1, C*(q+1)+C)+1, step):
        v = SB2(q, C, s)
        if v > best[0]: best = (v, s)
    return best

if __name__ == '__main__':
    import sys
    if sys.argv[1] == 'small':
        for q, Cs in [(3, [3, 4]), (4, [3, 4, 5]), (5, [4, 5, 6])]:
            for C in Cs:
                ex = {}
                for line in open(f'out/n_q{q}_C{C}.txt'):
                    if line[0] != '#': s, n = map(int, line.split()); ex[s] = n
                print(f'q={q} C={C}: ' + '  '.join(f's={s}:{log(n):.1f}/{SB2(q,C,s):.1f}' for s, n in sorted(ex.items())))
    if sys.argv[1] == 'thr':
        for C in range(3, 10):
            qs = [q for q in list(range(3, 200)) + list(range(200, 3000, 7))]
            last_pos = None
            for q in qs:
                v, s = maxB2(q, C)
                if v >= 0: last_pos = q
                if last_pos is not None and q > 2*last_pos + 20: break
            print(f'C={C}: largest scanned q with max S_B2 >= 0: {last_pos}', flush=True)
    if sys.argv[1] == 'pts':
        for q in [5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 27, 29, 31, 81]:
            print(q, ' '.join(f'C{C}:{maxB2(q,C)[0]:.1f}' for C in (3, 4, 5, 6)), flush=True)
