"""Evaluate the corrected D3 lemma on (1..4)-sets.

For a (1..4)-set S of PG(2,q): D = lines of load 2 or 3, d(P) = #D-lines through P,
tau_t(D) = least number of lines outside D whose addition makes every point t-covered.
Corrected D3 (gap-audit review, claim 17): tau_3(D) < 3.5(q+1) - |D|, i.e. sigma_3 := |D| + tau_3 - 3.5(q+1) < 0.
Printed per set: s, a = s-2q, f=|D|, min d, deficiency profile (#points with d=0,1,2), Delta = sum (3-d)^+,
elementary lower bounds  LBline = max( max_{l in D} Delta(l), min_{l notin D} Delta(l) )  and the LP bound,
exact tau_3 (HiGHS), sigma_2, sigma_3, sigma_4, and |D|+tau_3-4q.
Usage: python3 d3_eval.py SETFILE [timelimit]   (SETFILE lines 'q s seed : idx ...' or 'name q path')."""
import sys, time, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds, linprog
sys.path.insert(0, '.')
from plane import PG2, read_homog, S_A

def tau(P, W, t, tl=60.0, lp=False):
    inc = P.inc.astype(np.int64)
    w = inc[W].sum(0) if len(W) else np.zeros(P.N, dtype=np.int64)
    need = np.maximum(t - w, 0)
    if need.max() == 0: return 0, 0.0, True
    free = np.setdiff1d(np.arange(P.N), W)
    M = inc[free].T; rows = need > 0
    if lp:
        r = linprog(np.ones(len(free)), A_ub=-M[rows], b_ub=-need[rows], bounds=(0, 1), method='highs')
        return r.fun, r.fun, True
    res = milp(c=np.ones(len(free)), constraints=LinearConstraint(M[rows], lb=need[rows], ub=np.inf),
               integrality=np.ones(len(free)), bounds=Bounds(0, 1), options={'time_limit': tl, 'disp': False})
    if res.x is None: return None, None, False
    ub = int(round(res.fun)); lb = float(getattr(res, 'mip_dual_bound', ub) or ub)
    return ub, lb, res.status == 0

def evaluate(P, S, name, tl=60.0, ts=(2, 3, 4)):
    q = P.q; x = P.loads(S)
    assert 1 <= x.min() and x.max() <= 4, (name, x.min(), x.max())
    D = np.where((x == 2) | (x == 3))[0]; f = len(D)
    d = P.inc[D].astype(np.int64).sum(0)
    dem = np.maximum(3 - d, 0)
    lineDelta = P.inc.astype(np.int64) @ dem
    inD = np.zeros(P.N, bool); inD[D] = True
    LBline = max(lineDelta[inD].max() if inD.any() else 0, lineDelta[~inD].min())
    lpb, _, _ = tau(P, D, 3, lp=True)
    res = {}
    for t in ts:
        if t >= 4 and 4 * 2 >= q: pass
        ub, lb, ex = tau(P, D, t, tl=tl)
        res[t] = (ub, lb, ex)
    s = len(S); a = s - 2 * q
    sig = {t: f + res[t][0] - (t + 0.5) * (q + 1) for t in ts}
    prof = [int((d == j).sum()) for j in range(3)]
    print(f"{name:22s} q={q:2d} s={s:3d} a={a:3d} f={f:3d} mind={d.min()} n0,n1,n2={prof} Delta={dem.sum():4d} "
          f"LBline={LBline:3d} LP={lpb:6.2f} tau3={res[3][0]}{'' if res[3][2] else '(lb %.1f)' % res[3][1]} "
          + ' '.join(f"sig{t}={sig[t]:+.1f}" for t in ts)
          + f" D3={'HOLDS' if sig[3] < 0 else 'fails'} |D|+tau3-4q={f + res[3][0] - 4 * q:+d}", flush=True)
    return dict(q=q, s=s, a=a, f=f, prof=prof, Delta=int(dem.sum()), LBline=int(LBline), LP=lpb,
                tau=res, sig=sig)

if __name__ == '__main__':
    path = sys.argv[1]; tl = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0
    planes = {}
    for line in open(path):
        line = line.split('#')[0].strip()
        if not line: continue
        if ':' in line:
            head, idx = line.split(':'); q, s, seed = map(int, head.split())
            P = planes.setdefault(q, PG2(q)); S = list(map(int, idx.split())); name = f"q{q}_s{s}_seed{seed}"
        else:
            name, q, p = line.split(); q = int(q)
            P = planes.setdefault(q, PG2(q))
            S = S_A(P) if p == 'S_A' else read_homog(P, p)
        evaluate(P, S, name, tl)
