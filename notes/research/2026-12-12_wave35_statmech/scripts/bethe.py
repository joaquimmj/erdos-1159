"""Uniform Bethe entropy, annealed (hypergeometric, independent lines) entropy, and exact counts.
S_B(s) = N [ H_C(x) - q H(x) ],  x = s/N,  H_C(x) = max entropy of a law on subsets T of a (q+1)-line,
|T| in [1,C], with mean |T| = (q+1) x  (exchangeable tilt  p_j ~ binom(k,j) e^{theta j}).
S_A(s) = log binom(N,s) + N log P_hyp(1 <= load <= C)."""
from math import lgamma, log, exp, comb
import sys

def lbin(n, k): return lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1)
def H(x): return 0.0 if x <= 0 or x >= 1 else -x*log(x)-(1-x)*log(1-x)

def HC(k, C, m):
    """max entropy with sizes 1..C, mean m (1<=m<=C). returns -inf if infeasible."""
    if m < 1 or m > min(C, k): return float('-inf')
    js = range(1, min(C, k)+1); lb = [lbin(k, j) for j in js]
    def law(th):
        a = [l+th*j for l, j in zip(lb, js)]; M = max(a); w = [exp(t-M) for t in a]; Z = sum(w)
        return [t/Z for t in w]
    def mean(th): return sum(p*j for p, j in zip(law(th), js))
    lo, hi = -200.0, 200.0
    for _ in range(200):
        mid = (lo+hi)/2
        if mean(mid) < m: lo = mid
        else: hi = mid
    p = law((lo+hi)/2)
    return sum(pj*(l - log(pj)) for pj, l in zip(p, lb) if pj > 0)

def SB(q, C, s):
    N = q*q+q+1; k = q+1; x = s/N
    return N*(HC(k, C, k*x) - q*H(x))

def Phyp(N, s, k, C):
    tot = 0.0
    for j in range(1, min(C, k, s)+1):
        if s-j <= N-k: tot += exp(lbin(k, j)+lbin(N-k, s-j)-lbin(N, s))
    return tot

def SA(q, C, s):
    N = q*q+q+1; P = Phyp(N, s, q+1, C)
    return lbin(N, s) + (N*log(P) if P > 0 else float('-inf'))

def maxB(q, C):
    N = q*q+q+1; best = (float('-inf'), None)
    step = max(1, q//300)
    for s in range(q, min(N-1, C*(q+1)+C)+1, step):
        v = SB(q, C, s)
        if v > best[0]: best = (v, s)
    return best

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'small':
        for q, Cs in [(2, [3]), (3, [3, 4]), (4, [3, 4, 5]), (5, [4, 5, 6])]:
            for C in Cs:
                ex = {}
                for line in open(f'out/n_q{q}_C{C}.txt'):
                    if line[0] != '#': s, n = map(int, line.split()); ex[s] = n
                tot = sum(ex.values())
                print(f'q={q} C={C} total={tot} log={log(tot):.2f}')
                for s in sorted(ex):
                    print(f'   s={s:3d} log n_s={log(ex[s]):8.3f}  Bethe={SB(q,C,s):8.3f}  annealed={SA(q,C,s):8.3f}')
