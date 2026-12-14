r"""Angle (a): central-collineation hit statistics.
For a point set S in PG(2,q) and a centre P in S, a central collineation with centre P is
g_l(v) = v + l(v) P, l a nonzero linear form with 1 + l(P) != 0.  A 'request' at P is an ordered
pair (Q, R) of points of S \ {P}, Q != R, with P, Q, R collinear; it is met by g_l iff l(Q) = c(Q,R),
where R ~ Q + c P.  For each centre we compute over ALL q^3 forms
   M1(P) = max number of requests met by one map (= nonfixed hits; exact),
   Hk(P) = greedy number of distinct inputs Q hit by k maps (k = 1,2,4,8),
and U_k = (1/2) sum_P Hk(P) >= (1 - 1/e) * (upper bound for R_k(S) of the external notes).
Usage: python3 rk_stats.py <label> <p> <r> <setfile|random:n:seed|binary|sa:t> [ncentres] [seed]
"""
import sys, json, math
import numpy as np
from ff import GF, norm, loads, read_set

def requests_at(F, S, Sset, P):
    r"""list of (Q, c) with Q in S\{P}, g sends Q to another point of S iff l(Q) = c."""
    q = F.q
    req = []
    for Q in S:
        if Q == P:
            continue
        # points Q + c P, c != 0
        for c in range(1, q):
            R = norm(F, tuple(int(F.add[Q[i], F.mul[c, P[i]]]) for i in range(3)))
            if R in Sset:
                req.append((Q, c))
    return req

def count_forms(F, req, chunk=64):
    q = F.q
    cnt = np.zeros(q ** 3, dtype=np.int32)
    a = np.arange(q)
    for s in range(0, len(req), chunk):
        idxs = []
        for (Q, c) in req[s:s + chunk]:
            i = max(k for k in range(3) if Q[k])
            j, k = [t for t in range(3) if t != i]
            Ssum = F.add[F.mul[Q[j]][:, None], F.mul[Q[k]][None, :]]  # a*Qj + b*Qk
            li = F.mul[F.inv[Q[i]]][F.sub[c][Ssum]]
            comp = [None, None, None]
            comp[i] = li
            comp[j] = np.broadcast_to(a[:, None], (q, q))
            comp[k] = np.broadcast_to(a[None, :], (q, q))
            idxs.append((comp[0] * q * q + comp[1] * q + comp[2]).ravel())
        cnt += np.bincount(np.concatenate(idxs), minlength=q ** 3).astype(np.int32)
    return cnt

def singular_mask(F, P):
    q = F.q
    a = np.arange(q)
    l0, l1, l2 = np.meshgrid(a, a, a, indexing='ij')
    v = F.add[F.add[F.mul[P[0]][l0], F.mul[P[1]][l1]], F.mul[P[2]][l2]]
    one = 1
    return (F.add[one][v] == 0).ravel()

def centre_stats(F, S, Sset, P, ks=(1, 2, 4, 8)):
    q = F.q
    req = requests_at(F, S, Sset, P)
    m = len(req)
    sing = singular_mask(F, P)
    res = {'m': m}
    cur = list(req)
    got = 0
    kmax = max(ks)
    hist = None
    for step in range(1, kmax + 1):
        if not cur:
            if step in ks:
                res[f'H{step}'] = got
            continue
        cnt = count_forms(F, cur)
        cnt[sing] = -1
        cnt[0] = -1
        best = int(cnt.argmax())
        if step == 1:
            res['M1'] = int(cnt[best])
            hist = np.bincount(cnt[cnt >= 0], minlength=1)
        l = (best // (q * q), (best // q) % q, best % q)
        hitQ = set()
        for (Q, c) in cur:
            v = int(F.add[F.add[F.mul[l[0], Q[0]], F.mul[l[1], Q[1]]], F.mul[l[2], Q[2]]])
            if v == c:
                hitQ.add(Q)
        got += len(hitQ)
        cur = [(Q, c) for (Q, c) in cur if Q not in hitQ]
        if step in ks:
            res[f'H{step}'] = got
    res['hist'] = [int(x) for x in hist]
    return res

def poisson_max(lam, N):
    """smallest h with N * P(Pois(lam) >= h) < 1"""
    h, term, cdf = 0, math.exp(-lam), 0.0
    while True:
        cdf += term
        if N * max(1 - cdf, 0) < 1:
            return h + 1
        h += 1
        term *= lam / h
        if h > 10000:
            return h

def make_set(F, spec, rng):
    q = F.q
    if spec.startswith('random:'):
        _, n, seed = spec.split(':')
        rng2 = np.random.default_rng(int(seed))
        allp = [(x, y, 1) for x in range(q) for y in range(q)] + [(x, 1, 0) for x in range(q)] + [(1, 0, 0)]
        idx = rng2.choice(len(allp), int(n), replace=False)
        return sorted(allp[i] for i in idx)
    if spec == 'binary':
        # external notes (research/alteration, bf806bc), binary_spread: q = 2^(2j-1), t = 2^j
        j = (F.r + 1) // 2
        t = 2 ** j
        D = [1, 2, 4, 8, 15]  # four F_2-independent elements and their sum
        S = {(0, 1, 0)}
        for d in D:
            a = F.pw(d, t - 1)
            for x in range(q):
                S.add((x, int(F.mul[a, F.pw(x, t)]), 1))
        return sorted(S)
    if spec.startswith('sa:'):
        t = int(spec.split(':')[1])
        sq = set(int(F.mul[a, a]) for a in range(1, q))
        nu = next(a for a in range(2, q) if a not in sq)
        S = {(0, 1, 0)}
        for x in range(q):
            S.add((x, F.pw(x, t), 1))
            S.add((x, int(F.mul[nu, F.pw(x, t)]), 1))
        return sorted(S)
    return read_set(spec, F)

if __name__ == '__main__':
    label, p, r, spec = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    nc = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    seed = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    rng = np.random.default_rng(seed)
    F = GF(p, r)
    q = F.q
    S = make_set(F, spec, rng)
    Sset = set(S)
    n = len(S)
    ld = loads(F, S)
    centres = S if (nc == 0 or nc >= n) else [S[i] for i in sorted(rng.choice(n, nc, replace=False))]
    rows = [centre_stats(F, S, Sset, P) for P in centres]
    M1 = np.array([x['M1'] for x in rows])
    m = np.array([x['m'] for x in rows])
    lam = m / q
    pm = [poisson_max(l, q ** 3) - 1 for l in lam]
    out = dict(label=label, q=q, n=n, minload=int(ld.min()), cap=int(ld.max()), centres=len(centres),
               req_mean=float(m.mean()), lam_mean=float(lam.mean()),
               M1_mean=float(M1.mean()), M1_max=int(M1.max()), M1_over_n=float(M1.max() / n),
               poisson_max_mean=float(np.mean(pm)), poisson_max_max=int(max(pm)))
    for k in (1, 2, 4, 8):
        H = np.array([x[f'H{k}'] for x in rows])
        out[f'U{k}_over_nk'] = float(0.5 * H.mean() / k)   # (1/2) sum_P H_k / (n k), centres sampled
    print(json.dumps(out)); sys.stdout.flush()
    with open('out/rk_stats.jsonl', 'a') as f:
        f.write(json.dumps(out) + '\n')
