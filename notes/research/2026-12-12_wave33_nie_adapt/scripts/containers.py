#!/usr/bin/env python3
"""Kleitman-Winston-type container algorithm for cap-C sets (independent sets of the hypergraph of
(C+1)-subsets of lines), run on concrete cap-C sets S.

At each step v = argmax over undecided points A of Phi(v) = sum_{L ni v} (|A cap L| - 1) * theta^{|F cap L|}
(ties: smallest index).  If v in S it joins the fingerprint F and every point of A on a line L with
|F cap L| = C is removed (forbidden); otherwise v is discarded.  After |F| = f the container is X = F u A.
The run depends on S only through the membership answers for the chosen v, so X is a function of F
(standard replay property), and |family| <= sum_{i<=f} binom(N, i).

Reported per run: |S|, |X|, |X|/q, X blocking?, #lines missed by X, #full lines inside X, max load of X,
and the greedy number of points of X \\ S needed to complete S to a blocking set inside X."""
import sys, json, time
import numpy as np
from plane import get_plane, witness
from nearmiss import search, random_maximal, uncovered


def kw_container(P, S, C, f, theta=None):
    theta = float(P.q if theta is None else theta)
    inc = P.inc.astype(np.float64)
    N = P.N
    A = np.ones(N, dtype=bool)
    Fm = np.zeros(N, dtype=bool)
    nF = 0
    Sm = np.zeros(N, dtype=bool); Sm[list(S)] = True
    while nF < f and A.any():
        a_on = inc @ A.astype(np.float64)
        f_on = inc @ Fm.astype(np.float64)
        w = np.maximum(a_on - 1, 0) * theta ** f_on
        phi = inc.T @ w
        phi[~A] = -1
        v = int(np.argmax(phi))
        A[v] = False
        if Sm[v]:
            Fm[v] = True; nF += 1
            f_on = inc @ Fm.astype(np.float64)
            fullL = np.flatnonzero(f_on >= C)
            if len(fullL):
                kill = (P.inc[fullL].sum(axis=0) > 0)
                A &= ~kill
    X = Fm | A
    return X, nF


def greedy_complete(P, S, X):
    """greedy: points of X\\S needed to make S blocking (None if X is not blocking)"""
    ld = P.loads(S)
    unc = set(np.flatnonzero(ld == 0).tolist())
    cand = set(np.flatnonzero(X).tolist()) - set(S)
    k = 0
    while unc:
        best, bv = 0, None
        for v in cand:
            g = sum(1 for j in P.pts_on[v] if j in unc)
            if g > best:
                best, bv = g, v
        if bv is None:
            return None
        k += 1
        cand.discard(bv)
        for j in P.pts_on[bv]:
            unc.discard(j)
    return k


def report(P, S, X, C, label, f, nF):
    ld = P.loads(np.flatnonzero(X).tolist())
    q = P.q
    r = dict(q=q, C=C, set=label, f=f, nF=nF, S=len(S), S_unc=uncovered(P, S),
             X=int(X.sum()), X_over_q=round(X.sum() / q, 2), X_blocking=bool(ld.min() >= 1),
             X_missed=int((ld == 0).sum()), X_full_lines=int((ld == q + 1).sum()), X_maxload=int(ld.max()),
             X_heavy=int((ld > C).sum()), extra=greedy_complete(P, S, X))
    return r


def main():
    cases = [  # (q, C, kinds)  W = witness blocking cap-C set, NM = near-miss non-blocking, RM = random maximal
        (7, 3, ['NM', 'RM']), (7, 4, ['W', 'RM']),
        (9, 3, ['NM', 'RM']), (9, 4, ['W', 'RM']),
        (11, 3, ['NM', 'RM']), (11, 4, ['W', 'RM']),
        (13, 4, ['NM', 'RM']), (13, 5, ['W', 'RM']),
        (17, 4, ['NM', 'RM']), (17, 5, ['W', 'RM']),
        (27, 3, ['NM', 'RM']), (27, 4, ['W', 'RM']),
    ]
    out = []
    t0 = time.time()
    for q, C, kinds in cases:
        P = get_plane(q)
        for kind in kinds:
            if kind == 'W':
                Ss = [witness(P, q, C)]
            elif kind == 'NM':
                Ss = [search(P, C, iters=150 if q < 20 else 40, seed=s)[1] for s in (1, 2)]
            else:
                Ss = [random_maximal(P, C, seed=s) for s in (1, 2, 3)]
            for i, S in enumerate(Ss):
                for kappa in (0.5, 1.0, 10.0):
                    f = min(len(S), int(np.ceil(kappa * q)))
                    X, nF = kw_container(P, S, C, f)
                    r = report(P, S, X, C, '%s%d' % (kind, i), f, nF)
                    out.append(r)
                    print(json.dumps(r), flush=True)
    print('# time %.1fs' % (time.time() - t0), file=sys.stderr)


if __name__ == '__main__':
    main()
