"""Compare the exact generic-load law of H_{s,t}^{(e)}-invariant sets with the coupled model nu
(root-product coupling through the line class r) and with the naive uncoupled model.
Usage: python3 run_compare.py p [seed]"""
import sys, numpy as np
from torus_model import *

def profiles(p, s, t, e, rng, dl):
    pr = {}
    kaps = rng.permutation(np.arange(1, p))
    # (a) random fractional profile, mu ~ 3
    prof, mu, i = {}, 0.0, 0
    while mu < 3.0:
        k = int(kaps[i]); i += 1
        b = rng.integers(1, e + 1)
        prof[k] = set(rng.choice(e, b, replace=False).tolist()); mu += b / e
    pr['random'] = prof
    # (b) one class per curve (beta = 1/e), mu = 3
    pr['oneclass'] = {int(kaps[j]): {int(rng.integers(e))} for j in range(3 * e)}
    # (c) coset-structured: B = subgroup of index t (or 2) in Z_e, aligned offsets (same kappa class mod e)
    d = t if e % t == 0 else 2
    sub = set(range(0, e, d))
    ks = [k for k in range(1, p) if dl[k] % e == 0][: 3 * d]
    pr['coset_aligned'] = {k: sub for k in ks}
    # (d) coset-structured with random offsets
    pr['coset_random'] = {int(kaps[j]): sub for j in range(3 * d)}
    # (e) two whole curves plus a fractional remainder
    prof = {int(kaps[0]): set(range(e)), int(kaps[1]): set(range(e))}
    for j in range(2, 2 + e):
        prof[int(kaps[j])] = {int(rng.integers(e))}
    pr['two_whole_plus'] = prof
    return pr

def main():
    p = int(sys.argv[1]); seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    es = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
    rng = np.random.default_rng(seed)
    g, dl = dlog_table(p)
    for (s, t) in [(1, 2), (1, 3), (2, 3)]:
        for e in es:
            if (p - 1) % e:
                continue
            for name, prof in profiles(p, s, t, e, rng, dl).items():
                h = actual_hist(p, s, t, e, prof, dl)
                act = h / h.sum()
                nu = model_law(p, s, t, e, prof, dl, coupled=True)
                nai = model_law(p, s, t, e, prof, dl, coupled=False)
                n = max(len(act), len(nu))
                A, N, I = (np.pad(x, (0, n - len(x))) for x in (act, nu, nai))
                mu = fact_moments(A, 1)[1]
                tv = 0.5 * abs(A - N).sum(); tvi = 0.5 * abs(A - I).sum()
                fa = fact_moments(A, 8); fn = fact_moments(N, 8)
                rel = [fa[j] / fn[j] - 1 if fn[j] > 0 else float('nan') for j in range(2, 9)]
                print(f"p={p} (s,t)=({s},{t}) e={e:3d} {name:15s} mu={mu:.3f} P0 act={A[0]:.4f} "
                      f"model={N[0]:.4f} naive={I[0]:.4f} TV(act,model)={tv:.4f} TV(act,naive)={tvi:.4f} "
                      f"maxload={len(h)-1} relM2..8=" + " ".join(f"{x:+.3f}" for x in rel), flush=True)

main()
