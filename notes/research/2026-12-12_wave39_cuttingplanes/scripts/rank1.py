"""Rank-1 CG closure on uniform points: is t*1 in P^(1)? (MIP separation, |alpha_j| <= K)."""
import sys, time
from fractions import Fraction as Fr
from cg import Inst, uniform_interval, separate, exact_cert
q, C, K, tl = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
inst = Inst(q, C); N = inst.N
lo0, hi0 = uniform_interval(inst.base_rows, N)
a1, b1 = Fr(q + 1, N), Fr(C * q, N)   # from the rank-1 cuts k >= q+1, k <= Cq
print(f"q={q} C={C} N={N} LP interval [{lo0},{hi0}] = [{float(lo0):.4f},{float(hi0):.4f}]; "
      f"k-cuts give [{a1},{b1}] = [{float(a1):.4f},{float(b1):.4f}]", flush=True)
eps = Fr(1, 1000)
for t in [a1 + eps, (a1 + b1) / 2, b1 - eps, a1 - eps, b1 + eps]:
    t0 = time.time()
    r = separate(inst.base_rows, N, [float(t)] * N, K=K, tlim=tl)
    viol, alpha, beta, u, st = r
    msg = f"t={float(t):.4f}: best violation {viol:.4f} (status {st}, {time.time()-t0:.1f}s)"
    if viol > 1e-6:
        ec = exact_cert(inst.base_rows, N, alpha)
        msg += f" cut sum(alpha)={sum(alpha)} beta={beta} exact_beta={ec[0] if ec else None}"
    print(msg, flush=True)
