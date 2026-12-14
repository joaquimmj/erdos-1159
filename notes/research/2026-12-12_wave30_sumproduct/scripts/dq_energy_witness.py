"""e(l) = E_+(S minus l)/|S minus l|^3 over all lines l, for sets in PG(2,q), q = p^2 with p > C,
against random sets of the same size (several samples).  Also the window lower bound
max(2N^2 - N, N^4/q^2 + N^2 (1-N/q^2)^2/(1-q^-2)) and the random level 2N^2 + N^4/q^2."""
import sys, json
import numpy as np
from dq_plane import GF, Plane, energy_affine
from dq_cap4 import PK

def profile(Pl, S):
    es = []
    for l in range(Pl.N):
        E, n = energy_affine(Pl, S, l)
        es.append((E / n ** 3, E, n, l))
    return es

if __name__ == '__main__':
    q = int(sys.argv[1]); fn = sys.argv[2]; nrand = int(sys.argv[3])
    p, k = PK[q]
    F = GF(p, k); Pl = Plane(F)
    S = list(map(int, open(fn).read().split()))
    ld = Pl.loads(S)
    es = profile(Pl, S)
    best = max(es)
    worst = min(es)
    rng = np.random.default_rng(7)
    rmax = []
    for _ in range(nrand):
        R = list(rng.choice(Pl.N, size=len(S), replace=False))
        rmax.append(max(profile(Pl, R))[0])
    e, E, n, l = best
    lb = max(2 * n * n - n, n ** 4 / q ** 2 + n * n * (1 - n / q ** 2) ** 2 / (1 - q ** -2.0))
    res = dict(q=q, file=fn.split('/')[-1], size=len(S), loads=[int(ld.min()), int(ld.max())],
               e_max=round(e, 5), N_at_max=n, E_at_max=E, E_over_N2=round(E / n ** 2, 3),
               random_level_over_N2=round(2 + n * n / q ** 2, 3), lower_bound_over_N2=round(lb / n ** 2, 3),
               e_min=round(worst[0], 5), E_over_N2_at_min=round(worst[1] / worst[2] ** 2, 3),
               random_e_max=[round(x, 5) for x in sorted(rmax)],
               witness_below_all_random=bool(e < min(rmax)))
    print(json.dumps(res))
    with open('../out/deepen_energy.jsonl', 'a') as f:
        f.write(json.dumps(res) + '\n')
