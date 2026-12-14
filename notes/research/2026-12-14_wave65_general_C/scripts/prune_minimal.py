"""Prune a blocking set to a minimal blocking subset (random order, optional 'fewest created tangents' rule)
and report the tangent count of the result.  Tests whether minimality forces a positive tangent density.

usage: python3 -B prune_minimal.py label p r spec[+spec2...] [seed] [rule]
  several specs joined by '+' : union of the sets (second and later sets are moved by a random
  diagonal collineation first, prime fields only), e.g. a nearly 2-fold blocking set.
  rule = random | greedy (remove the removable point creating the fewest tangents).
"""
import sys, os, json
import numpy as np
import tfield as T


def run(label, p, r, spec, seed=1, rule='random'):
    F = T.GF(p, r); q = F.q; N = q * q + q + 1
    rng = np.random.default_rng(seed)
    AP = T.all_points(F)
    parts = spec.split('+')
    S = set()
    for k, sp in enumerate(parts):
        A = T.read_set(sp, F) if os.path.exists(sp) else T.model_set(F, sp)
        if k > 0:
            assert F.prime
            while True:
                M = rng.integers(0, p, size=(3, 3))
                if round(np.linalg.det(M)) % p != 0:
                    break
            A = T.index_of(F, (AP[A] @ M.T) % p)
        S |= set(A.tolist())
    S = np.array(sorted(S))
    ld = T.loads(F, AP[S])
    assert ld.min() >= 1
    out = dict(label=label, q=q, rule=rule, s0=len(S), cap0=int(ld.max()), t1_0=int((ld == 1).sum()))
    inc = T.points_on(F, AP)          # row i: indices of the q+1 lines through point i (self-dual coordinates)
    alive = np.zeros(N, dtype=bool); alive[S] = True
    while True:
        cand = [x for x in np.nonzero(alive)[0] if ld[inc[x]].min() >= 2]
        if not cand:
            break
        if rule == 'greedy':
            cost = [int((ld[inc[x]] == 2).sum()) for x in cand]
            m = min(cost)
            cand = [x for x, c in zip(cand, cost) if c == m]
        x = int(rng.choice(cand))
        alive[x] = False
        ld[inc[x]] -= 1
    s1 = int(alive.sum())
    t1 = int((ld == 1).sum())
    tau = np.array([(ld[inc[x]] == 1).sum() for x in np.nonzero(alive)[0]])
    out.update(s1=s1, alpha1=round(s1 / q, 3), cap1=int(ld.max()), t1=t1, t1_over_q2=round(t1 / q ** 2, 4),
               t1_over_s=round(t1 / s1, 2), tau_min=int(tau.min()), tau_max=int(tau.max()),
               hist={int(k): int(v) for k, v in enumerate(np.bincount(ld)) if v})
    return out


if __name__ == '__main__':
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    rule = sys.argv[6] if len(sys.argv) > 6 else 'random'
    o = run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], seed, rule)
    os.makedirs('out', exist_ok=True)
    with open('out/prune_minimal.jsonl', 'a') as f:
        f.write(json.dumps(o) + '\n')
    print(json.dumps(o))
