#!/usr/bin/env python3
"""Consistency check of the admissibility lemma against the solver verdicts.

Lemma (the proof of Theorem T of W15-sq-lemmaP-thmT, restated): if S is a (1..C)-set of PG(2,p) invariant under
mu_d < F_{p^2}^* acting on AG(2,p) = F_{p^2} (spec gl2:d:f), then h = gcd(d, p-1) <= C (the kernel mu_h consists of
homologies with centre O and axis l_inf; Lemma P) and e = d/h <= C (the image acts semiregularly on the p+1 points
of l_inf, so |S cap l_inf| is a positive multiple of e). Same for mm:m / mm2:m (homology of order m): m <= C.

usage: admissible_check.py C result_files...
Prints, for every RESULT line of a gl2/mm spec, admissible yes/no and the verdict; flags an inadmissible spec with
verdict SOL (would refute the lemma or the code) and counts inadmissible specs that were NOT closed by the solver.
"""
import sys
from math import gcd


def admissible(spec, p, C):
    t = spec.split(':')
    if t[0] == 'gl2':
        d = int(t[1]); h = gcd(d, p - 1); return h <= C and d // h <= C
    if t[0] in ('mm', 'mm2'):
        return int(t[1]) <= C
    return None


def main():
    C = int(sys.argv[1])
    bad, open_inadm, n = 0, 0, 0
    for fn in sys.argv[2:]:
        for ln in open(fn):
            if not ln.startswith('RESULT'): continue
            kv = dict(x.split('=', 1) for x in ln.split() if '=' in x)
            p, spec = int(kv['p']), kv['spec']
            a = admissible(spec, p, C)
            if a is None: continue
            verdict = next((w for w in ln.split() if w in ('SOL', 'UNKNOWN', 'EXHAUSTED', 'TRIVIAL_UNSAT', 'INFEASIBLE',
                                                          'NOSOL', 'DFS_TIMEOUT', 'SKIP_FEW', 'SKIP')), '?')
            n += 1
            if not a and verdict == 'SOL': bad += 1; print('CONTRADICTION', ln.strip())
            if not a and verdict in ('UNKNOWN', 'NOSOL', 'DFS_TIMEOUT'): open_inadm += 1; print('inadmissible but open:', ln.strip())
    print(f'checked {n} gl2/mm results: {bad} contradictions; {open_inadm} inadmissible specs left open by the solvers')


if __name__ == '__main__':
    main()
