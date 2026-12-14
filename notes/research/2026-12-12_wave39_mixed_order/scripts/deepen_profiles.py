"""Pencil profiles at outside points of minimal defect, for C = 4 sets.
For each Q notin S: n_i(Q) = #lines through Q of load i, e_Q = 2 n2 + n3, n_Q = n2+n3+n4.
Reports s, u = s-2q, T, r = (-T) mod 3, min e_Q, k = (min e_Q - r)/3, the number of Q at the minimum, the profiles
(n1,n2,n3,n4) occurring at the minimum, and #Q with e_Q <= r+3."""
import sys, glob, os, collections, json
import numpy as np, plane, sets

def profile(P, S):
    q = P.q; x = np.zeros(P.N, dtype=bool); x[list(S)] = True
    load = P.inc[:, x].sum(1)
    assert load.min() >= 1 and load.max() <= 4, (load.min(), load.max())
    s = len(S); T = s - q - 1; r = (-T) % 3
    prof = {}
    for Q in range(P.N):
        if x[Q]: continue
        L = load[P.inc[:, Q]]
        n = tuple(int((L == i).sum()) for i in (1, 2, 3, 4))
        prof[Q] = n
    e = {Q: 2*n[1] + n[2] for Q, n in prof.items()}
    emin = min(e.values()); k = (emin - r) // 3
    assert (emin - r) % 3 == 0
    atmin = collections.Counter(prof[Q] for Q in prof if e[Q] == emin)
    t = [int((load == i).sum()) for i in (1, 2, 3, 4)]
    F = t[1] + t[2]
    return dict(q=q, s=s, u=s-2*q, T=T, r=r, emin=emin, k=k, n_atmin=sum(atmin.values()),
                profiles_atmin={str(kk): v for kk, v in atmin.items()},
                n_le_r3=sum(1 for v in e.values() if v <= r+3), n_out=len(e),
                e_hist=dict(sorted(collections.Counter(e.values()).items())), t=t, theta=(t[2]/F if F else None))

def load_coords(P, path):
    return sorted({P.index(v) for v in plane.read_coords(path)})

if __name__ == '__main__':
    R = '../../../../results/'
    jobs = []
    for q, path in [(7, R+'q7_cap4.txt'), (11, R+'q11_cap4.txt')]: jobs.append((f'{os.path.basename(path)}', q, path))
    for q in (9, 27, 81): jobs.append((f'S_A({q})', q, None))
    for f in sorted(glob.glob('../data/ls/q*_C4_seed*.txt')) + sorted(glob.glob('../data/ls_deepen/q*_C4_seed*.txt')):
        q = int(os.path.basename(f).split('_')[0][1:]); jobs.append((os.path.basename(f), q, f))
    Ps = {}; res = []
    for name, q, path in jobs:
        if q not in Ps: Ps[q] = plane.PG2(q)
        P = Ps[q]
        S = sets.S_A(P) if path is None else load_coords(P, path)
        d = profile(P, S); d['name'] = name; res.append(d)
        print(f"{name:22s} q={q:3d} s={d['s']:4d} u={d['u']:3d} r={d['r']} emin={d['emin']} k={d['k']} "
              f"#min={d['n_atmin']:5d}/{d['n_out']} profiles@min={d['profiles_atmin']} #(e<=r+3)={d['n_le_r3']} "
              f"t={d['t']} theta={d['theta'] if d['theta'] is None else round(d['theta'],3)}", flush=True)
    json.dump(res, open('../data/deepen_profiles.json', 'w'), indent=1)
