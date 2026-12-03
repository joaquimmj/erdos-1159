"""Necessary conditions for a minimal cap-4 blocking set S of PG(2,p) (default p=13), |S|=s.
Point types: P in S -> a=(a1..a4) line counts through P by |l∩S|; P notin S -> b=(b1..b4).
Equations (all exact double counts):
 (E0) #S-points = s, #other = N-s
 (E1) sum_P a_i(P) = (p+1) t_i ; sum_{P in S} a_i(P) = i t_i
 (E2) every two distinct lines meet in exactly one point:
      sum_P a_i a_j = t_i t_j (i<j),  sum_P C(a_i,2) = C(t_i,2)
Minimality: a1>=1 for P in S. Case k: max_{P in S} a4 = k.
Usage: python3 ilp_pairs.py [p] [mode]  mode = 't' (per s,t) or 'k' (per (k,s) case, any t)"""
import sys, itertools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
p, N = 13, 183  # overridden in __main__

def tvecs(s):
    out = []
    for t4 in range(N+1):
        for t3 in range(N+1-t4):
            # sum t = N, sum i t = (p+1)s, sum i(i-1) t = s(s-1)
            # t2 from third: 2 t2 = s(s-1) - 6 t3 - 12 t4
            r = s*(s-1) - 6*t3 - 12*t4
            if r < 0 or r % 2: continue
            t2 = r//2
            t1 = (p+1)*s - 2*t2 - 3*t3 - 4*t4
            if t1 < 0 or t1+t2+t3+t4 != N: continue
            out.append((t1, t2, t3, t4))
    return out

def types(total, weight, lo1):
    # vectors (c1..c4), sum = p+1, sum w_i c_i = total
    res = []
    for c4 in range(p+2):
        for c3 in range(p+2-c4):
            for c2 in range(p+2-c4-c3):
                c1 = p+1-c2-c3-c4
                if c1 < lo1: continue
                v = (c1, c2, c3, c4)
                if sum(w*c for w, c in zip(weight, v)) == total: res.append(v)
    return res

def feasible(s, t, k=None):
    A = [a for a in types(s-1, (0, 1, 2, 3), 1) if k is None or a[3] <= k]
    B = types(s, (1, 2, 3, 4), 0)
    nA, nB = len(A), len(B)
    V = [np.array(a) for a in A] + [np.array(b) for b in B]
    rows, rhs = [], []
    def add(coefs, r): rows.append(coefs); rhs.append(r)
    add([1]*nA + [0]*nB, s)
    add([0]*nA + [1]*nB, N-s)
    for i in range(4):
        add([v[i] for v in V], (p+1)*t[i])
        add([a[i] for a in A] + [0]*nB, (i+1)*t[i])
    for i in range(4):
        for j in range(i, 4):
            if i == j: add([v[i]*(v[i]-1)//2 for v in V], t[i]*(t[i]-1)//2)
            else: add([v[i]*v[j] for v in V], t[i]*t[j])
    M = np.array(rows, dtype=float); r = np.array(rhs, dtype=float)
    cons = [LinearConstraint(M, r, r)]
    if k is not None:
        cons.append(LinearConstraint(np.array([[1 if (q < nA and A[q][3] == k) else 0 for q in range(nA+nB)]], float), 1, np.inf))
    res = milp(np.zeros(nA+nB), constraints=cons, integrality=np.ones(nA+nB), bounds=Bounds(0, N))
    return res.status == 0, res

if __name__ == '__main__':
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 13
    mode = sys.argv[2] if len(sys.argv) > 2 else 't'
    N = p*p+p+1
    lo = 3*(p+1)//2  # Blokhuis bound only as a reporting floor; all s from quadratic bound are tried
    for s in range(1, N):
        T = tvecs(s)
        if not T: continue
        if mode == 't':
            ok = [t for t in T if feasible(s, t)[0]]
            bad = [t for t in T if t not in ok]
            print(f"s={s}: {len(T)} t-vectors, {len(ok)} pass (E0-E2); t4 of passing: {[t[3] for t in ok]}; excluded t4: {[t[3] for t in bad]}", flush=True)
        else:
            for k in range(0, p+2):
                ok = [t for t in T if feasible(s, t, k)[0]]
                if ok: print(f"case k={k} s={s}: feasible t4 {[t[3] for t in ok]}", flush=True)
