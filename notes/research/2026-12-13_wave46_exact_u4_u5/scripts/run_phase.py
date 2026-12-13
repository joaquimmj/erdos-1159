"""Exact Gowers norms of the pure phase w^P, P = Tr(m^a b), a = 3(q-3)/4, and the resulting rigorous upper
bound on rho_d of the two-graph dual load f (triangle inequality on f = w^P + w^-P + 1/q - 1[b=0] - 2*1[m=0]):
   ||f||_{U^d} <= 2 ||w^P||_{U^d} + 1/q + 3 q^{-(d+1)/2^d},   rho_d(f) = ||f||_{U^d} / sqrt(v).
Usage: nice -n 19 python3 run_phase.py 27:3,4,5 243:3,4,5 2187:3,4 ; appends to ../data/run_phase_out.txt"""
import os, sys, time
import numpy as np
from common import GF, HERE, dual_load
from twograph import twograph
from phase import Mtable, exponent, phase_U

OUT = os.path.join(HERE, os.pardir, 'data', 'run_phase_out.txt')


def log(s):
    print(s, flush=True)
    with open(OUT, 'a') as fh:
        fh.write(s + '\n')


def v_twograph(F):
    h = dual_load(F, twograph(F)).astype(float)
    return float(((h - h.mean()) ** 2).mean())


if __name__ == '__main__':
    for arg in sys.argv[1:]:
        q, ds = arg.split(':')
        q = int(q)
        r = int(round(np.log(q) / np.log(3)))
        F = GF(3, r)
        a = exponent(q)
        M = Mtable(F, a)
        # check M(m)^2 m^3 = chi(m) (the bounded-degree algebraic relation used in the proof)
        ms = np.arange(1, q)
        lhs = F.mul(F.powv(M[ms], 2), F.powv(ms, 3))
        chi = F.powv(ms, (q - 1) // 2)
        assert np.array_equal(lhs, chi), 'M^2 m^3 != chi'
        v = v_twograph(F)
        log(f'q={q} a={a} (wt3 = {sum(int(c) for c in np.base_repr(a, 3))}), checked M(m)^2 m^3 = chi(m); v(f) = {v:.6f}')
        for d in map(int, ds.split(',')):
            t = time.time()
            C, U = phase_U(F, M, d)
            nrm = U ** (2.0 ** -d)
            ub = (2 * nrm + 1.0 / q + 3 * q ** (-(d + 1) / 2 ** d)) / np.sqrt(v)
            log(f'  d={d}: ||w^P||_U^{2**d} = {C}/q^{d+1} = {U:.6e};  q^2 * that = {q*q*U:.4f};  ||w^P||_U{d} = {nrm:.4f};  '
                f'rigorous rho_{d}(f) <= {ub:.4f}   ({time.time()-t:.0f}s)')
