"""BR-4 first test: defect renormalisation of (1..4)-sets.
D = t2 + t3 (lines of load 2 or 3); identity D = 3q - (a-1)(a-4)/2 with s = 2q + a;
w(P) = number of defect lines through P; case A = every point on >= 1 defect line.
Control: D uniformly random lines (same q), 200 draws."""
import sys, numpy as np
sys.path.insert(0, '.')
from plane import PG2, read_homog, S_A
R = '../../'
sets = [(5, 'drafts', '../../../../drafts/barriers_note/witnesses/PG2_5_cap4_9pts.txt'),
        (7, 'q7_cap4', R + '2026-12-12_wave32_mobius_helfgott/data/q7_cap4.txt'),
        (11, 'q11_cap4(Klein)', R + '2026-12-12_wave32_mobius_helfgott/data/q11_cap4.txt'),
        (9, 'S_A(9)', None), (27, 'S_A(27)', None)]
rng = np.random.default_rng(1)
for q, name, path in sets:
    P = PG2(q)
    S = S_A(P) if path is None else read_homog(P, path)
    x = P.loads(S); assert x.min() >= 1 and x.max() <= 4, (name, x.min(), x.max())
    s = len(S); a = s - 2 * q
    t = [int((x == k).sum()) for k in range(5)]
    D = t[2] + t[3]
    Dform = 3 * q - (a - 1) * (a - 4) / 2
    defect = (x == 2) | (x == 3)
    w = P.inc[defect].sum(0)
    hist = np.bincount(w)
    caseA = int(w.min()) >= 1
    # random control: D random lines
    ctrl_max, ctrl_f5 = [], []
    for _ in range(200):
        L = rng.choice(P.N, D, replace=False)
        wr = P.inc[L].sum(0); ctrl_max.append(int(wr.max())); ctrl_f5.append(float((wr >= 5).mean()))
    print(f"{name:16s} q={q:2d} s={s:3d} a={a:3d} t={t[1:]} D={D} formula={Dform:.1f} 3q+1={3*q+1} "
          f"caseA={caseA} max_w={int(w.max())} frac(w>=5)={(w>=5).mean():.3f} "
          f"w-hist={hist.tolist()[:12]}{'...' if len(hist)>12 else ''} | ctrl max_w med={int(np.median(ctrl_max))} "
          f"ctrl frac(w>=5)={np.mean(ctrl_f5):.3f} | t1+t2 mod q={(t[1]+t[2])%q}")
