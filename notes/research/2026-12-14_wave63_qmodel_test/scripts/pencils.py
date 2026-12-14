"""Pencil statistics behind cubic_gap / cubic_joint / negative_concentration / cusp_trace
on SA(q,t,nu) (char 3) and on the same formula at primes (controls).
X1 = affine graph y = x^t (smooth locus when t = 3), X2 = affine graph y = nu x^t."""
import json, sys, random
import numpy as np
from qsets import build

def run(p, r, t, ncent=400, seed=1):
    F, PL, nu, g1, g2, cusp, S = build(p, r, t)
    q = F.q
    i1 = PL.loads(np.array(g1)); i2 = PL.loads(np.array(g2))
    ldS = PL.loads(np.array(S))
    Sset = set(S); X1 = set(g1); X2 = set(g2)
    rng = random.Random(seed)
    off = [i for i in range(PL.N) if i not in X1 and i not in X2 and i != cusp]
    cents = off if len(off) <= ncent else rng.sample(off, ncent)
    joint = np.zeros((q + 2, q + 2), dtype=np.int64)
    for c in cents:
        thr = np.where(PL.on_line(PL.pts[c]))[0]  # lines through c (duality: same array)
        for L in thr:
            joint[min(i1[L], q + 1), min(i2[L], q + 1)] += 1
    tot = joint.sum()
    def fr(a, b):
        return float(joint[a, b] / tot)
    m1 = {k: float(joint[k, :].sum() / tot) for k in (0, 1, 2, 3)}
    m2 = {k: float(joint[:, k].sum() / tot) for k in (0, 1, 2, 3)}
    res = dict(q=q, t=t, centres=len(cents), lines=int(tot),
               P_split1=m1[3], P_split2=m2[3], P_empty1=m1[0], P_empty2=m2[0],
               P_split_both=fr(3, 3), pred_split_both=1 / 36,
               P_empty_both=fr(0, 0), pred_empty_both=1 / 9,
               P_split_both_over_product=fr(3, 3) / (m1[3] * m2[3]) if m1[3] * m2[3] else None,
               P_empty_both_over_product=fr(0, 0) / (m1[0] * m2[0]) if m1[0] * m2[0] else None)
    # cubic_gap key count with X = X1 (smooth affine graph), A = S cap X1, R = S minus X1
    A = X1 & Sset
    R = Sset - X1
    a = len(A); rho = len(R)
    Lmask = (i1 == 3)
    kA = PL.loads(np.array(sorted(A))); kR = PL.loads(np.array(sorted(R)))
    Ls = np.where(Lmask)[0]
    k = kA[Ls].astype(float); rr = kR[Ls].astype(float); y = k + rr
    res.update(cubic_gap=dict(a=a, rho=rho, alpha=a / q, nL=int(len(Ls)), q2_over_6=q * q / 6,
               sum_kr=float((k * rr).sum()), a_rho_over_2=a * rho / 2,
               mean_k=float(k.mean()), mean_kk1=float((k * (k - 1)).mean()), mean_r=float(rr.mean()),
               mean_kr=float((k * rr).mean()), mean_r4y=float((rr * (4 - y)).mean()),
               pred_r4y=2 - 5 * (a / q) + 3 * (a / q) ** 2))
    # number of L-lines through centres in R (prediction q/6 for centres off X)
    cnt = []
    for c in list(R)[:200]:
        thr = np.where(PL.on_line(PL.pts[c]))[0]
        cnt.append(int(Lmask[thr].sum()))
    res['L_lines_through_R_centres'] = dict(min=min(cnt), max=max(cnt), mean=float(np.mean(cnt)), pred=q / 6)
    # cubic_joint Theorem 2 with k = 2 cubics X1, X2
    a1 = len(X1 & Sset); a2 = len(X2 & Sset); M = a1 + a2
    res['cubic_joint'] = dict(a1=a1, a2=a2, M=M, bound_2p_over_3=2 * q / 3,
                              lhs1=a1 * max(0, 2 * M - a1 - q) ** 2, p52=q ** 2.5,
                              offX1_on_X2=len((X2 & Sset) - X1))
    # cusp_trace orbits: n_t = #{x != 0 : (x, t x^3) in R}
    if t == 3:
        nt = {}
        for i in R:
            x, yv, z = PL.pts[i]
            if z == 1 and x != 0:
                tt = F.m(yv, int(F.inv[F.pw(x, 3)]))
                nt[tt] = nt.get(tt, 0) + 1
        res['cusp_orbits'] = dict(n_orbits=len(nt), max_nt=max(nt.values()) if nt else 0,
                                  sqrt_q=q ** 0.5)
    return res

if __name__ == '__main__':
    allr = {}
    for args in [(3, 3, 3), (3, 4, 3), (3, 5, 3), (3, 5, 9), (29, 1, 3), (31, 1, 3), (37, 1, 3), (61, 1, 3)]:
        r = run(*args)
        print(json.dumps(r)); sys.stdout.flush()
        allr[f"{r['q']}_{r['t']}"] = r
    json.dump(allr, open('out/pencils.json', 'w'), indent=1)
