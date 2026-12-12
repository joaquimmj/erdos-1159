#!/usr/bin/env python3
"""Numerical checks for Theorem K* (diagonal groups H_{s,t} = {diag(a^s, a^t, 1)}, gcd(s,t) = 1, 0 < s < t).

Checks, for each (p, s, t):
 (1) 1-D reduction: orbit invariant c(x,y) = y^s x^-t, line class gamma(alpha,beta) = beta^(t-s) alpha^-t for
     y = alpha x + beta; the load of a generic line on the orbit c equals N(c*gamma), where
     N(w) = #{a in F_p^* : w^u a^t - w^v a^s - 1 = 0}, s u - t v = 1.  Checked on every generic line and every orbit.
 (2) distribution of N(w) over w in F_p^* against the fixed-point distribution of S_t (Chebotarev prediction).
 (3) joint zero density over gamma for k random distinct orbits against d_t^k (d_t = derangement fraction).
 (4) side-orbit sizes (p-1)/gcd(e, p-1) for e = s, t, t-s.
Usage: python3 kstar_check.py   (single core, a few seconds to a few minutes)
"""
import math, random, itertools, sys
import numpy as np

def egcd(a, b):
    if b == 0: return a, 1, 0
    g, x, y = egcd(b, a % b); return g, y, x - (a // b) * y

def fixed_point_dist(t):
    cnt = [0] * (t + 1)
    for perm in itertools.permutations(range(t)):
        cnt[sum(1 for i, x in enumerate(perm) if i == x)] += 1
    tot = math.factorial(t); return [c / tot for c in cnt]

def Ntable(p, s, t):
    g, u, v = egcd(s, t)            # s*u + t*v' = 1  -> v = -v'
    assert g == 1
    v = -v
    a = np.arange(1, p, dtype=np.int64)
    at = np.array([pow(int(x), t, p) for x in a], dtype=np.int64)
    as_ = np.array([pow(int(x), s, p) for x in a], dtype=np.int64)
    N = np.zeros(p, dtype=np.int64)
    for w in range(1, p):
        A = pow(w, u % (p - 1), p); B = pow(w, v % (p - 1), p)
        N[w] = int(np.count_nonzero((A * at - B * as_ - 1) % p == 0))
    return N

def check(p, s, t, k_list=(2, 3, 4), ntrials=200, full=True, rng=random.Random(1)):
    out = {}
    N = Ntable(p, s, t)
    # (2) distribution
    dist = np.bincount(N[1:], minlength=t + 1)[:t + 1] / (p - 1)
    out['Ndist'] = dist.round(4).tolist(); out['St'] = [round(x, 4) for x in fixed_point_dist(t)]
    # (1) direct check of the 1-D reduction on all generic lines, all orbits
    if full:
        xs = np.arange(1, p, dtype=np.int64)
        inv = lambda z: pow(int(z), p - 2, p)
        bad = 0; tested = 0
        for alpha in range(1, p):
            ga_inv_t = pow(inv(alpha), t, p)
            for beta in range(1, p):
                ys = (alpha * xs + beta) % p
                m = ys != 0
                x1, y1 = xs[m], ys[m]
                # c = y^s * x^-t, vectorised via exponent tables
                c = (POW[s][y1] * POWINV[t][x1]) % p
                cnt = np.bincount(c, minlength=p)
                gam = pow(beta, t - s, p) * ga_inv_t % p
                # compare: for all c, cnt[c] == N[c*gam]
                cs = np.arange(1, p)
                pred = N[(cs * gam) % p]
                bad += int(np.count_nonzero(cnt[1:] != pred)); tested += p - 1
        out['reduction_mismatches'] = bad; out['reduction_tests'] = tested
    # (3) joint zero density
    dt = fixed_point_dist(t)[0]
    gam = np.arange(1, p, dtype=np.int64)
    res = {}
    for k in k_list:
        fr = []
        for _ in range(ntrials):
            T = rng.sample(range(1, p), k)
            z = np.ones(p - 1, dtype=bool)
            for c in T: z &= N[(c * gam) % p] == 0
            fr.append(z.mean())
        res[k] = (round(float(np.mean(fr)), 4), round(dt ** k, 4), round(float(np.min(fr)), 4))
    out['zero_density(mean,pred,min)'] = res
    out['side_orbit_sizes'] = [(p - 1) // math.gcd(e, p - 1) for e in (s, t, t - s)]
    return out

if __name__ == '__main__':
    cases_full = [(101, 2, 5), (131, 2, 5), (61, 3, 5), (151, 2, 5), (97, 3, 4), (109, 2, 3), (101, 1, 3)]
    cases_dist = [(2003, 2, 5), (2003, 3, 5), (4001, 2, 7), (4001, 3, 7), (2003, 1, 4), (4001, 4, 5)]
    for (p, s, t) in cases_full + cases_dist:
        global POW, POWINV
        POW = {e: np.array([pow(x, e, p) for x in range(p)], dtype=np.int64) for e in (s, t)}
        POWINV = {e: np.array([pow(x, (p - 1 - e) % (p - 1), p) if x else 0 for x in range(p)], dtype=np.int64)
                  for e in (s, t)}
        r = check(p, s, t, full=(p, s, t) in cases_full)
        print(f'p={p} (s,t)=({s},{t}) gcds(s,t,t-s | p-1)={[math.gcd(e, p-1) for e in (s, t, t-s)]}', r, flush=True)
