#!/usr/bin/env python3
"""Check of the coefficient inequality behind Theorem B-flat (deepen2.md 3.2).

For profiles B_c subset Z_e (density beta_c) with Fourier coefficients Bhat_c(m) = e^-1 sum_{b in B_c} w^{-mb},
  W_j(c_1..c_j) := sum_{m in Z_e^j, sum m = 0, m != 0} prod_l |Bhat_{c_l}(m_l)|
satisfies  W_j <= e^{(j-2)/2} prod_l sqrt(beta_{c_l})   (j >= 2),
and summing over curve sequences,  sum_c W_j <= e^{(j-2)/2} (sum_c sqrt beta_c)^j = e^{(j-2)/2} rho^j mu^j,
rho := sum_c sqrt(beta_c) / mu in [1, sqrt(e)].  Old bound: e^{j-1} mu^j.
Refined: with tau := sum_c sqrt(beta_c(1-beta_c)) / mu,
  sum_c W_j <= mu^j Phi_j,  Phi_j := sum_{q=2}^{j} C(j,q) e^{(q-2)/2} tau^q   (column 'refined').
Prints, for random and single-class profiles, the exact total W (all curve sequences, via the convolution
nu^{*j}(0)), the new bound and the old bound.
"""
import numpy as np
from math import comb
rng = np.random.default_rng(1)


def total_W(profiles, e, j):
    # nu(m) = sum_c |Bhat_c(m)|; total over curve sequences = (nu^{*j})(0) - mu^j
    nu = np.zeros(e)
    for B in profiles:
        ind = np.zeros(e); ind[list(B)] = 1.0
        nu += np.abs(np.fft.fft(ind)) / e
    mu = sum(len(B) / e for B in profiles)
    nuh = np.fft.fft(nu)
    conv0 = np.real(np.fft.ifft(nuh ** j))[0]
    return conv0 - mu ** j, mu


print(f"{'profile':28s} {'e':>4s} {'j':>2s} {'mu':>6s} {'rho':>6s} {'W exact':>12s} {'new bnd':>12s} {'old bnd':>12s} {'tau':>6s} {'refined':>12s}")
for e in (12, 36, 101):
    for kind in ("single-class", "random dens 0.5", "thick (>=0.8)", "mixed"):
        prof = []
        if kind == "single-class":
            prof = [{int(rng.integers(e))} for _ in range(3 * e)]
        elif kind == "random dens 0.5":
            prof = [set(np.nonzero(rng.random(e) < 0.5)[0].tolist()) or {0} for _ in range(6)]
        elif kind == "thick (>=0.8)":
            prof = [set(np.nonzero(rng.random(e) < 0.9)[0].tolist()) for _ in range(3)]
        else:
            prof = [set(range(e)), set(range(e))] + [{int(rng.integers(e))} for _ in range(e)]
        mu = sum(len(B) / e for B in prof)
        rho = sum(np.sqrt(len(B) / e) for B in prof) / mu
        tau = sum(np.sqrt(len(B) / e * (1 - len(B) / e)) for B in prof) / mu
        for j in (3, 4):
            W, _ = total_W(prof, e, j)
            print(f"{kind:28s} {e:4d} {j:2d} {mu:6.2f} {rho:6.2f} {W:12.4g} {e**((j-2)/2)*(rho*mu)**j:12.4g} {e**(j-1)*mu**j:12.4g} {tau:6.2f} {mu**j*sum(comb(j,q)*e**((q-2)/2)*tau**q for q in range(2,j+1)):12.4g}")
