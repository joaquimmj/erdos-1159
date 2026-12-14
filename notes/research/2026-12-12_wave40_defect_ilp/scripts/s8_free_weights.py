"""Prop F' check: Lemma-T bounds from the free weights mu_b(n) = residue of b(n-1) mod p in [1, p-1] (n >= 2),
mu_b(1) = 0, on one direction with profile (v2, v3, v4) at the C = 4 centre (s = 2p+2, w = 1, e = p+1).
For a set M' of directions with this profile, the count of memo section 2 gives |M'| <= max(h, h(|A|-h)/(a-h)),
h = v2 mu(2) + v3 mu(3) + v4 mu(4) (must be <= p-2), a = e + sigma, sigma = v2+v3+v4, |A| = p+e.
Reported: min over b and over profiles with defect degree d = v2+2v3 in [0, 30] of bound/(p+1-w), split by d.
Writes ../data/s8_free_weights.json."""
import os, json

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
res = {}
for p in (101, 1009):
    w = 1; s = 2 * p + 2; e = s - w - p; A = p + e; M = p + 1 - w
    best = {}
    for v3 in range(0, 16):
        for v2 in range(0, 31 - 2 * v3):
            d = v2 + 2 * v3
            if (e - d) % 3 or e - d < 0:
                continue
            v4 = (e - d) // 3
            sig = v2 + v3 + v4; a = e + sig
            for b in range(1, p):
                mu = [(b * (n - 1)) % p for n in (2, 3, 4)]
                if 0 in mu:
                    continue
                h = v2 * mu[0] + v3 * mu[1] + v4 * mu[2]
                if h > p - 2 or a <= h:
                    continue
                B = max(h, h * (A - h) / (a - h))
                key = min(d, 3)
                if key not in best or B < best[key][0]:
                    best[key] = (B, b, (v2, v3, v4), h)
    res[p] = {str(k): dict(bound_over_M=round(v[0] / M, 4), b=v[1], profile=v[2], h=v[3]) for k, v in sorted(best.items())}
    print(p, res[p])
json.dump(res, open(os.path.join(OUT, 's8_free_weights.json'), 'w'), indent=1)
