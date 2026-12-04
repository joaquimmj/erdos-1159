"""Level-1 counting LP of results/counting (E0)-(E2) plus the polynomial-method conditions of NOTE.md:
  Lemma P (per S-type), Lemma Delta_1 (per S-type), Lemma Delta_w, w=2,3,4 (aggregated linear inequality).
For every case (k,s) of gen_cube.py p --list and every spectrum t with 4 t4 <= k s, decides LP feasibility (HiGHS)
with and without the new conditions; for the newly infeasible (s,t,k) writes an exact Farkas certificate.
usage: python3 lp_o.py p [smax]   -> certs_o_p{p}.json, prints a table."""
import sys, os, json, itertools
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog

p = int(sys.argv[1]); N = p*p + p + 1
SMAX = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 10**9
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..'))

def tv(s):
    for t4 in range(N+1):
        for t3 in range(N+1):
            r = s*(s-1) - 6*t3 - 12*t4
            if r < 0 or r % 2: continue
            t2 = r//2; t1 = (p+1)*s - 2*t2 - 3*t3 - 4*t4
            if t1 >= 0 and t1+t2+t3+t4 == N: yield (t1, t2, t3, t4)

def delta_ok(s, w):
    e = s - w - p
    return 0 <= e <= p - 2 and s < 3*p + 3 - 2*w

def beta(s, t, w):
    e = s - w - p
    return t[2] + 2*t[3] + (w-1)*(w-2) - w*(s-p-2) - e*(e-1)

def lemmaP(s, v):
    v1, v2, v3, v4 = v; e = s - p - 1
    ok = v2 + v3 + v4 <= e + 1
    ok = ok and ((v3 + v4 <= e) if e % p else (v3 + v4 <= e - 1 or v2 == 0))
    ok = ok and ((v4 <= e - 1) if (e*(e-1)) % p else (v4 <= e - 2 or v3 == 0))
    return ok

def stypes(s, k, t, new):
    out = []
    for v in itertools.product(range(p+2), repeat=4):
        if sum(v) != p+1 or v[0] < 1 or v[1] + 2*v[2] + 3*v[3] != s-1 or v[3] > k: continue
        if new and not lemmaP(s, v): continue
        if new and delta_ok(s, 1) and v[0] < beta(s, t, 1): continue
        out.append(v)
    return out

def otypes(s):
    return [v for v in itertools.product(range(p+2), repeat=4) if sum(v) == p+1 and v[0]+2*v[1]+3*v[2]+4*v[3] == s]

def rows_of(inS, v):
    R = [inS, 1-inS]
    for i in range(4): R += [v[i], v[i]*inS]
    for i in range(4):
        for j in range(i, 4): R.append(v[i]*(v[i]-1)//2 if i == j else v[i]*v[j])
    return R

def rhs(s, t):
    R = [s, N-s]
    for i in range(4): R += [(p+1)*t[i], (i+1)*t[i]]
    for i in range(4):
        for j in range(i, 4): R.append(t[i]*(t[i]-1)//2 if i == j else t[i]*t[j])
    return R

def system(s, t, k, new):
    A = stypes(s, k, t, new); B = otypes(s)
    cols = [(1, v) for v in A] + [(0, v) for v in B]
    Meq = np.array([rows_of(b, v) for b, v in cols], float).T
    req = rhs(s, t)
    # inequality rows, as  row . x >= bound
    ineq = [([1 if (b and v[3] == k) else 0 for b, v in cols], 1, 'k')]
    if new:
        for w in (2, 3, 4):
            if delta_ok(s, w) and t[w-1] > 0:
                ineq.append(([v[w-1]*v[0] if b else 0 for b, v in cols], t[w-1]*beta(s, t, w), f'D{w}'))
    return cols, Meq, req, ineq

def feasible(s, t, k, new):
    cols, Meq, req, ineq = system(s, t, k, new)
    if not cols: return False
    Aub = -np.array([r for r, _, _ in ineq], float); bub = -np.array([b for _, b, _ in ineq], float)
    res = linprog(np.zeros(len(cols)), A_ub=Aub, b_ub=bub, A_eq=Meq, b_eq=np.array(req, float),
                  bounds=[(0, None)]*len(cols), method='highs')
    return res.status == 0

def farkas(s, t, k):
    """y (free, eq rows), lam >= 0 (ineq rows):  w = Meq^T y + sum lam_r row_r <= 0 on every column,
    y.req + sum lam_r bound_r > 0."""
    cols, Meq, req, ineq = system(s, t, k, True)
    m = Meq.shape[0]; n = len(cols); r = len(ineq)
    Ain = np.array([row for row, _, _ in ineq], float).T if r else np.zeros((n, 0))
    Aub = np.hstack([Meq.T, Ain])
    Aeq = np.array([list(map(float, req)) + [float(b) for _, b, _ in ineq]])
    bounds = [(None, None)]*m + [(0, None)]*r
    res = linprog(np.zeros(m + r), A_ub=Aub, b_ub=np.zeros(n), A_eq=Aeq, b_eq=[1.0], bounds=bounds, method='highs')
    if res.status != 0: return None
    Mi = [[int(round(x)) for x in row] for row in Meq.tolist()]
    for D in (10**3, 10**5, 10**7, 10**9, 10**12):
        y = [F(x).limit_denominator(D) for x in res.x]
        y = y[:m] + [max(F(0), a) for a in y[m:]]
        ok = True
        for q in range(n):
            wq = sum(y[a]*Mi[a][q] for a in range(m)) + sum(y[m+j]*ineq[j][0][q] for j in range(r))
            if wq > 0: ok = False; break
        val = sum(y[a]*req[a] for a in range(m)) + sum(y[m+j]*ineq[j][1] for j in range(r))
        if ok and val > 0:
            return {'s': s, 't': list(t), 'k': k, 'y': [str(a) for a in y[:m]],
                    'lam': {ineq[j][2]: str(y[m+j]) for j in range(r)}}
    return 'round-fail'

if __name__ == '__main__':
    cases = [tuple(int(w[2:]) for w in l.split()[:2]) for l in os.popen(f'python3 {REPO}/src/gen_cube.py {p} --list') if l.startswith('k=')]
    certs, fails = [], []
    for k, s in cases:
        if s > SMAX: continue
        old, newl = [], []
        for t in tv(s):
            if 4*t[3] > k*s: continue
            if not feasible(s, t, k, False): continue
            old.append(t[3])
            if feasible(s, t, k, True): newl.append(t[3])
            else:
                c = farkas(s, t, k)
                (certs.append(c) if isinstance(c, dict) else fails.append((s, t, k, c)))
        print(f'k={k} s={s}: old LP t4 {old} -> new {newl}' + ('  EXCLUDED' if old and not newl else ''), flush=True)
    json.dump(certs, open(f'certs_o_p{p}.json', 'w'), indent=0)
    print(len(certs), 'new certificates; fails:', fails)
