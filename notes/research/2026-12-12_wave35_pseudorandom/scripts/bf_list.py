#!/usr/bin/env python3
"""Two-graph list structures read as list-recovery received words for RS[q,2] (lines y = mx + b).

Lists L_x = {f(x), -f(x)}; agreement of codeword mx+b = |S_aff ∩ line|.
 q = 27, f = x^3 : Bruen–Fisher (subspace-polynomial mechanism): agreements in {1,..,4}, never 0.
 q = p prime, f = x^3 : the same lists at a prime; report fraction of codewords with agreement 0
 (Chebotarev prediction for two independent S_3 fibres: (1/3)^2 = 1/9) and the max agreement.

usage: bf_list.py q [q ...]
"""
import sys
import numpy as np
from gf import GF


def run(q):
    F = GF(q)
    x = np.arange(q)
    f = F.mul[F.mul[x, x], x]
    g = F.neg[f]
    hist = np.zeros(8, dtype=np.int64)
    for m in range(q):
        mx = F.mul[m, x]
        # b-values hit: b = f(x) - m x, b = g(x) - m x
        bf = F.sub[f, mx]
        bg = F.sub[g, mx]
        cnt = np.bincount(bf, minlength=q) + np.bincount(bg, minlength=q)
        # the point (0,0) lies on both graphs: counted twice, S is a set
        cnt[0] -= 1
        hist += np.bincount(cnt, minlength=8)[:8]
    tot = hist.sum()
    print("q %4d  agreement histogram over the q^2 non-vertical lines:" % q,
          {k: int(v) for k, v in enumerate(hist) if v},
          " P(0) = %.4f  max = %d" % (hist[0] / tot, max(k for k, v in enumerate(hist) if v)))


if __name__ == "__main__":
    for a in sys.argv[1:]:
        run(int(a))
