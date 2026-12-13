"""Inter-graph perspectivity detector for two-graph sets in PG(2,q).

A two-graph set has affine columns Y_x (x in F_q) of size 1 or 2.  A split (f,g) chooses
{f(x),g(x)} = Y_x.  A perspectivity with centre R = (0:1:0) is exactly a map
    phi_{a,b,c}: (x,y) -> (x, a*y + b*x + c),  a != 0,  (a,b,c) != (1,0,0)
(the projectivities fixing every line through R and the line at infinity; a = 1: elation, axis
through R; a != 1: homology with axis the non-vertical line y = (b x + c)/(1-a)).
Agreement A(phi) = #{x : |Y_x|=2 and phi maps one point of Y_x to the other}
                 + #{x : |Y_x|=1 and phi fixes the point}.
For a fixed phi the best split is chosen column by column, so max_phi A(phi) is the exact
optimum over all 2^{#cols} splits and all phi -- no greedy search is needed.  All phi are
enumerated exhaustively (q^2 (q-1) maps), via a histogram over (a,b,c).
Classes reported (max agreement inside the class):
  T : translations y -> y + c            (g - f constant)
  E : all elations (a = 1)               (g - f affine in x)
  H0: homologies with axis y = 0 (b=c=0)  (g/f constant, original coordinates)
  H : all homologies (a != 1)            (= H0 after the best AGL(1,q) x shear normalisation)
  P : all perspectivities with centre R  (= max(E, H))
  Hm1: homologies with a = -1 (involutions; these stabilise S_aff, the Lemma P regime)
  Hn : homologies with a not in {1,-1};  Pn = max(E, Hn)  (phi does not stabilise S_aff)
Also the null-model samplers.
"""
import json, sys
import numpy as np
from gf import GF

_FIELDS = {}


def field(p, r):
    if (p, r) not in _FIELDS:
        _FIELDS[(p, r)] = GF(p, r)
    return _FIELDS[(p, r)]


def columns(S, q):
    cols = [[] for _ in range(q)]
    for i in S:
        if i < q * q:
            cols[i // q].append(i % q)
    return cols


def scores(cols, F):
    q = F.q
    A = np.arange(1, q)                       # a in F^*
    Bv = np.arange(q)
    cnt = np.zeros(q * q * q, dtype=np.int64)  # index (a, b, c) -> a*q*q + b*q + c
    for x, Y in enumerate(cols):
        if len(Y) == 0:
            continue
        pairs = [(Y[0], Y[1]), (Y[1], Y[0])] if len(Y) == 2 else [(Y[0], Y[0])]
        idx = []
        for (u, v) in pairs:
            cvec = F.SUB[v, F.MUL[A, u]]                      # v - a u, per a
            g = F.SUB[cvec[:, None], F.MUL[Bv, x][None, :]]   # c = (v - a u) - b x
            idx.append((A[:, None] * q * q + Bv[None, :] * q + g).ravel())
        idx = np.unique(np.concatenate(idx))
        cnt[idx] += 1
    cnt = cnt.reshape(q, q, q)
    cnt[1, 0, 0] = 0  # identity excluded
    E = cnt[1]
    T = E[0, 1:].max()
    Eall = E.max()
    H = np.concatenate([cnt[a].ravel() for a in range(2, q)]).max() if q > 2 else 0
    H0 = max(cnt[a, 0, 0] for a in range(2, q)) if q > 2 else 0
    am1 = int(F.SUB[0, 1])  # the element -1
    Hm1 = int(cnt[am1].max()) if am1 != 1 else 0
    Hn = max([int(cnt[a].max()) for a in range(2, q) if a != am1] or [0])
    return dict(T=int(T), E=int(Eall), H0=int(H0), H=int(H), P=int(max(Eall, H)), Hm1=Hm1, Hn=Hn,
                Pn=int(max(Eall, Hn)))


def random_profile(cols, q, rng):
    out = []
    for Y in cols:
        out.append(list(rng.choice(q, size=len(Y), replace=False)))
    return out


if __name__ == "__main__":
    # quick self-test on Construction A and on a random set
    for (p, r) in [(3, 2), (3, 3), (5, 2)]:
        F = field(p, r)
        q = F.q
        nu = int(F.gen)  # generator is not a (p-1)-th power when p > 2
        f = [F.pow(x, p) for x in range(q)]
        g = [int(F.MUL[nu, F.pow(x, p)]) for x in range(q)]
        cols = [sorted(set([f[x], g[x]])) for x in range(q)]
        print("Construction A q=%d:" % q, scores(cols, F))
    F = field(13, 1)
    rng = np.random.default_rng(1)
    print("random q=13:", scores(random_profile([[0, 1]] * 13, 13, rng), F))
