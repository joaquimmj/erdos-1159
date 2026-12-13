"""Moment LP with cubic data.  For a (1..C)-set S with A = S n E (E a plane cubic, |A| = a),
the line profile of A is determined by a and T = #(lines with 3 points of A) (Prop. 2):
  N3 = T, N2 = C(a,2) - 3T, N1 = a(p+1) - 2 N2 - 3 N3, N0 = N - N1 - N2 - N3.
Variables x[k,b] = #lines with k points of A and b points of B = S \\ A, 1 <= k+b <= C.
Equalities: sum_b x[k,b] = N_k; sum b x = |B|(p+1); sum b(b-1) x = |B|(|B|-1);
sum k b x = a |B|.  Report, for each (alpha = a/(p+1), tau = T / (C(a,2)/3)), whether some
|B| makes the LP feasible.  Field-agnostic (no primality enters)."""
import math
import sys

import numpy as np
from scipy.optimize import linprog


def feasible(p, a, T, C, B):
    N = p * p + p + 1
    N3 = T
    N2 = math.comb(a, 2) - 3 * T
    N1 = a * (p + 1) - 2 * N2 - 3 * N3
    N0 = N - N1 - N2 - N3
    if min(N0, N1, N2, N3) < 0:
        return None
    Nk = [N0, N1, N2, N3]
    var = [(k, b) for k in range(4) for b in range(0, C + 1) if 1 <= k + b <= C]
    A_eq, b_eq = [], []
    for k in range(4):
        A_eq.append([1.0 if kk == k else 0.0 for kk, bb in var]); b_eq.append(Nk[k])
    A_eq.append([bb for kk, bb in var]); b_eq.append(B * (p + 1))
    A_eq.append([bb * (bb - 1) for kk, bb in var]); b_eq.append(B * (B - 1))
    A_eq.append([kk * bb for kk, bb in var]); b_eq.append(a * B)
    r = linprog(np.zeros(len(var)), A_eq=np.array(A_eq, float), b_eq=np.array(b_eq, float),
                bounds=[(0, None)] * len(var), method='highs')
    return r.status == 0


def main():
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 1009
    for C in (4, 5):
        print('p=%d C=%d : rows alpha = a/(p+1), cols tau = T/(C(a,2)/3); entry = feasible |B|/p range or "--"' % (p, C))
        taus = [0.0, 0.25, 0.5, 0.75, 1.0]
        print('alpha  ' + '  '.join('tau=%.2f      ' % t for t in taus))
        for alpha in [0.1, 0.25, 0.4, 0.5, 0.6, 0.75, 0.9, 1.0]:
            a = int(round(alpha * (p + 1)))
            row = []
            for tau in taus:
                T = int(tau * math.comb(a, 2) / 3)
                ok = [B for B in range(0, C * p + 2, max(1, p // 50)) if feasible(p, a, T, C, B)]
                row.append('%.2f..%.2f   ' % (ok[0] / p, ok[-1] / p) if ok else '--          ')
            print('%.2f   ' % alpha + '  '.join(row))
        print()


if __name__ == '__main__':
    main()
