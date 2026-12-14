"""Construct the char-3 cap-4 sets and prime-field controls; line profiles.
Sets (all contain the point (0:1:0)):
  SA(q, t, nu) = {(x, x^t)} u {(x, nu x^t)} u {(0:1:0)}, nu a non-square.
  q = 27, 81, 243 with t = 3 (W33 Thm A / W25 section 3 two-graph, Bruen-Fisher type);
  q = 243 with t = 9 (Frobenius two-graph, W59b Prop T; grid_dispersion section 5 family).
Prime controls: same formula at p = 29, 31, 37 (not blocking, cap up to 6)."""
import sys, json
import numpy as np
from gf import GF, Plane

def build(p, r, t, nu=None):
    F = GF(p, r)
    PL = Plane(F)
    q = F.q
    if nu is None:
        nu = next(a for a in range(2, q) if not F.is_sq(a))
    g1 = [PL.idx[(x, F.pw(x, t), 1)] for x in range(q)]
    g2 = [PL.idx[(x, F.m(nu, F.pw(x, t)), 1)] for x in range(q)]
    cusp = PL.idx[(0, 1, 0)]
    S = sorted(set(g1) | set(g2) | {cusp})
    return F, PL, nu, g1, g2, cusp, S

def profile(PL, S):
    ld = PL.loads(np.array(S))
    h = np.bincount(ld, minlength=8)
    return ld, {int(k): int(v) for k, v in enumerate(h) if v}

if __name__ == '__main__':
    out = {}
    for (p, r, t) in [(3, 3, 3), (3, 4, 3), (3, 5, 3), (3, 5, 9), (29, 1, 3), (31, 1, 3), (37, 1, 3)]:
        F, PL, nu, g1, g2, cusp, S = build(p, r, t)
        q = F.q
        ld, h = profile(PL, S)
        s = len(S)
        D = h.get(2, 0) + h.get(3, 0)
        rec = dict(q=q, t=t, nu=nu, s=s, profile=h, D=D, D_over_q=D / q, s_mod3=s % 3,
                   cap=int(ld.max()), blocking=bool(ld.min() >= 1))
        if ld.min() >= 1 and ld.max() <= 4:
            rec['identity_8D'] = (8 * D, 24 * q + 9 - (2 * s - 4 * q - 5) ** 2)
            # defect lines through each point
            defect = np.where((ld == 2) | (ld == 3))[0]
            Lines = PL.P[defect]
            cnt = np.zeros(PL.N, dtype=np.int32)
            for L in Lines:
                cnt += PL.on_line(tuple(int(c) for c in L))
            rec['Z_size'] = int((cnt == 0).sum())
            rec['Z_in_S'] = int(sum(1 for i in np.where(cnt == 0)[0] if i in set(S)))
        print(json.dumps(rec)); sys.stdout.flush()
        out[f'{q}_{t}'] = rec
    json.dump(out, open('out/profiles.json', 'w'), indent=1)
