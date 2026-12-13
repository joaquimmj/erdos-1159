#!/usr/bin/env python3
"""Segre-type envelope (reduced and with multiplicities) at points of S: for a (1..C)-set S of PG(2,q), the deficiency at P in S is
t = sum over lines l through P of (C - |l cap S|) = (C-1)(q+1) + 1 - |S| (the same for every P).
The envelope polynomial T_P (degree t) satisfies G_P * T_P = (X^{q-1}-1)^{C-1}-type identities; a Segre-type
conclusion 'deficient lines lie on a dual curve of class ~ t' is vacuous when t >= d_gen(M), M = number of
deficient lines (load < C), since then any M lines lie on such a dual curve.  Prints t, M, d_gen(M), ratio.
"""
import sys, os, re, glob, json, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ff import Plane, normalize
from interp_census import WIT, read, plane, d0gen, R
rng = random.Random(7)

if __name__ == '__main__':
    items = []
    q = 27; sets = json.load(open(R + '2026-12-10_wave19_charfilter_proofmining/W19-charfilter/sets_q27.json'))
    items.append(('W19_q27', 27, sorted(sets[0])))
    sets = json.load(open(R + '2026-12-10_wave19_charfilter_proofmining/W19-charfilter/sets_q9.json'))
    items.append(('W19_q9[4]', 9, sorted(sets[4])))
    for g in WIT:
        for fn in sorted(glob.glob(g)):
            if 'signed' in fn: continue
            m = re.search(r'(?:p|q|PG2_)(\d+)', os.path.basename(fn)); qq = int(m.group(1))
            if qq <= 103: items.append((os.path.basename(fn), qq, read(fn, qq)))
    for name, q, S in items:
        P = plane(q); L = P.loads(S); C = int(L.max()); s = len(S)
        t = (C - 1) * (q + 1) + 1 - s
        M = int(np.count_nonzero(L < C)); dg = d0gen(M)
        m = C - L; E = int((m * (m + 1) // 2).sum())          # conditions for multiplicity C - load
        b1 = (t + 1) * (t + 2) // 2; b2 = (2 * t + 1) * (2 * t + 2) // 2
        print('%-28s q=%-4d C=%d |S|=%-4d deficiency t=%-4d  #lines load<C M=%-6d d_gen(M)=%-4d t/d_gen=%.2f  mult-conditions E=%-7d E/binom(t+2,2)=%.2f E/binom(2t+2,2)=%.2f'
              % (name, q, C, s, t, M, dg, t / dg, E, E / b1, E / b2), flush=True)
