r"""Angles (a)/(c): explicit lower bounds for R_1(S) (one central collineation per point of S)
and the 'two successes on a collinear triple' count of reciprocal_axes section 1
(external notes, research/alteration, bf806bc).

Two choices of one map g_P per centre P in S:
  BEST  : g_P = a central collineation at P with the maximum number of nonfixed hits (exact max);
  COORD : the coordinated greedy of global_reciprocity section 1 with k = 1 (each accepted edge
          {P,Q} with target R puts the request Q -> R at P and P -> R at Q, at most 3 independent
          requests per centre), completed by the max-hit form among those meeting the block.
Reported: rec = #unordered {P,Q} with g_P(Q) = g_Q(P) in S (a lower bound for R_1(S));
          T3 = #unordered collinear triples; succ_j = #triples with exactly j successful entries
          (entry P succeeds if g_P maps one of the other two points to the other);
          upper = n*M1max/2 (no choice of single maps can give more reciprocal pairs).
Usage: python3 rk_recip.py <label> <p> <r> <spec> [seed]
"""
import sys, json, itertools
import numpy as np
from ff import GF, norm, loads
from rk_stats import requests_at, count_forms, singular_mask, make_set

def lin(F, l, Q):
    return int(F.add[F.add[F.mul[l[0], Q[0]], F.mul[l[1], Q[1]]], F.mul[l[2], Q[2]]])

def image(F, l, P, Q):
    c = lin(F, l, Q)
    return norm(F, tuple(int(F.add[Q[i], F.mul[c, P[i]]]) for i in range(3)))

def det3(F, a, b, c):
    m, s = F.mul, F.sub
    def d2(x, y, z, w):
        return int(s[m[x, y], m[z, w]])
    t0 = int(m[a[0], d2(b[1], c[2], b[2], c[1])])
    t1 = int(m[a[1], d2(b[0], c[2], b[2], c[0])])
    t2 = int(m[a[2], d2(b[0], c[1], b[1], c[0])])
    return int(F.add[F.sub[t0, t1], t2])

def independent(F, vs):
    if len(vs) <= 1:
        return True
    if len(vs) == 2:
        return vs[0] != vs[1]
    return det3(F, *vs) != 0

def forms_meeting(F, block):
    """boolean mask over q^3 forms meeting all requests (Q, c) of the block"""
    q = F.q
    a = np.arange(q)
    l0, l1, l2 = np.meshgrid(a, a, a, indexing='ij')
    ok = np.ones((q, q, q), dtype=bool)
    for (Q, c) in block:
        v = F.add[F.add[F.mul[Q[0]][l0], F.mul[Q[1]][l1]], F.mul[Q[2]][l2]]
        ok &= (v == c)
    return ok.ravel()

def run(F, S, seed):
    q = F.q
    rng = np.random.default_rng(seed)
    Sset = set(S)
    n = len(S)
    idx = {P: i for i, P in enumerate(S)}
    req = [requests_at(F, S, Sset, P) for P in S]
    cdict = [{} for _ in S]            # cdict[i][(Q,R)] = c
    for i, P in enumerate(S):
        for (Q, c) in req[i]:
            R = norm(F, tuple(int(F.add[Q[t], F.mul[c, P[t]]]) for t in range(3)))
            cdict[i][(Q, R)] = c
    cnts, sing = [], []
    for i, P in enumerate(S):
        cnt = count_forms(F, req[i]).astype(np.int64)
        sm = singular_mask(F, P)
        cnt[sm] = -1
        cnt[0] = -1
        cnts.append(cnt)
    M1 = [int(c.max()) for c in cnts]
    # collinear triples
    triples = set()
    for i, P in enumerate(S):
        for (Q, R) in cdict[i]:
            triples.add(frozenset((P, Q, R)))
    T3 = len(triples)

    def evaluate(forms):
        img = [dict() for _ in S]
        for i, P in enumerate(S):
            l = forms[i]
            for (Q, R), c in cdict[i].items():
                if lin(F, l, Q) == c:
                    img[i][Q] = R
        rec = 0
        for i, P in enumerate(S):
            for Q, R in img[i].items():
                j = idx[Q]
                if j > i and img[j].get(P) == R:
                    rec += 1
        succ = [0, 0, 0, 0]
        for tr in triples:
            a, b, c = tuple(tr)
            s = 0
            for (X, Y, Z) in ((a, b, c), (b, a, c), (c, a, b)):
                im = img[idx[X]]
                if im.get(Y) == Z or im.get(Z) == Y:
                    s += 1
            succ[s] += 1
        return rec, succ

    def unflat(b):
        return (b // (q * q), (b // q) % q, b % q)

    best_forms = [unflat(int(c.argmax())) for c in cnts]
    rec_best, succ_best = evaluate(best_forms)

    # coordinated greedy, k = 1
    edges = []
    for tr in triples:
        a, b, c = tuple(tr)
        for (X, Y, Z) in ((a, b, c), (a, c, b), (b, c, a)):
            edges.append((X, Y, Z))        # edge {X,Y}, target Z
    order = rng.permutation(len(edges))
    block = [[] for _ in S]               # list of (Q, R)
    used = set()
    acc = 0
    for e in order:
        P, Q, R = edges[e]
        if frozenset((P, Q)) in used:
            continue
        i, j = idx[P], idx[Q]
        if len(block[i]) >= 3 or len(block[j]) >= 3:
            continue
        okP = independent(F, [x[0] for x in block[i]] + [Q]) and independent(F, [x[1] for x in block[i]] + [R])
        okQ = independent(F, [x[0] for x in block[j]] + [P]) and independent(F, [x[1] for x in block[j]] + [R])
        if okP and okQ:
            block[i].append((Q, R)); block[j].append((P, R))
            used.add(frozenset((P, Q))); acc += 1
    coord_forms = []
    fail = 0
    for i, P in enumerate(S):
        mask = forms_meeting(F, [(Q, cdict[i][(Q, R)]) for (Q, R) in block[i]])
        c = np.where(mask, cnts[i], -1)
        b = int(c.argmax())
        if c[b] < 0:
            fail += 1
            b = int(cnts[i].argmax())
        coord_forms.append(unflat(b))
    rec_coord, succ_coord = evaluate(coord_forms)
    return dict(n=n, T3=T3, M1_mean=float(np.mean(M1)), M1_max=int(max(M1)),
                upper_rec=float(sum(M1) / 2),
                rec_best=rec_best, succ_best=succ_best,
                accepted=acc, block_fail=fail, rec_coord=rec_coord, succ_coord=succ_coord,
                rec_best_over_n=rec_best / n, rec_coord_over_n=rec_coord / n,
                two_plus_best_over_T3=(succ_best[2] + succ_best[3]) / T3,
                two_plus_coord_over_T3=(succ_coord[2] + succ_coord[3]) / T3)

if __name__ == '__main__':
    label, p, r, spec = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    F = GF(p, r)
    S = make_set(F, spec, np.random.default_rng(seed))
    ld = loads(F, S)
    out = dict(label=label, q=F.q, minload=int(ld.min()), cap=int(ld.max()))
    out.update(run(F, S, seed))
    print(json.dumps(out)); sys.stdout.flush()
    with open('out/rk_recip.jsonl', 'a') as f:
        f.write(json.dumps(out) + '\n')
