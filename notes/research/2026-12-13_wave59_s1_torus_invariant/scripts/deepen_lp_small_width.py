#!/usr/bin/env python3
"""Non-Poisson moment LP for widths t = 2, 3 (deepen.md, Section 5.1).

For an H_{s,t}^{(e)}-invariant set with curve profile beta_c in [0,1] (fraction of curve C_c in S),
mu = sum beta_c, P_k = sum beta_c^k = mu * m_{k-1}, where m_i = E_w[b^i] for the probability measure
w = sum (beta_c/mu) delta_{beta_c} on [0,1], Proposition B+ gives (p large, t^j e^{j-1} <= p^{1/2-eps}):
   j <= 2t-1 :  M_j = mu^j + sum_{k=t+1}^{j} j!/(j-k)! lam_k P_k mu^{j-k}            (lam_k = [x^k] log e_t(x))
   j  = 2t   :  M_j = (same model) + Delta,
                -C(2t,t)/2 * mu^2 m_{2t-2} <= Delta <= C(2t,t)/2 * mu^2 m_{2t-3}.
We ask: for which C does a probability law pi on {1..C} with these factorial moments exist for some mu in [1, C]?
Two versions of the profile constraint:
  outer: (m_0..m_K) only required to satisfy the Hausdorff inequalities E[b^i (1-b)^k] >= 0 (k + i <= K)
         -> infeasible here => infeasible for every true profile (up to the mu grid);
  inner: w supported on a grid of b in [0,1] -> feasible here => a profile realising it exists.
Also the 'fractional' case (m_i = 0 for i >= 1, Poisson moments up to 2t) for comparison.
Usage: python3 deepen_lp_small_width.py t Cmax [mu_step] [Jmax]   (Jmax <= 2t: use only moments j <= Jmax)
"""
import sys
from math import comb, factorial
import numpy as np
import sympy as sp
from scipy.optimize import linprog


def lam(t, kmax):
    x = sp.symbols('x')
    et = sum(x ** i / sp.factorial(i) for i in range(t + 1))
    ser = sp.series(sp.log(et), x, 0, kmax + 1).removeO()
    return [float(ser.coeff(x, k)) for k in range(kmax + 1)]


def ff(v, j):
    r = 1
    for i in range(j):
        r *= (v - i)
    return r


def feasible(t, C, mu, mode, bgrid=None, K=None, J=None):
    J = 2 * t if J is None else J
    L = lam(t, J) if not hasattr(feasible, 'L%d' % t) else getattr(feasible, 'L%d' % t)
    setattr(feasible, 'L%d' % t, L)
    npi = C
    if mode == 'inner':
        nm = len(bgrid)
    elif mode == 'outer':
        nm = K  # m_1..m_K
    else:
        nm = 0
    nv = npi + nm
    Aeq, beq, Aub, bub = [], [], [], []
    # sum pi = 1
    row = np.zeros(nv); row[:npi] = 1; Aeq.append(row); beq.append(1.0)
    if mode == 'inner':
        row = np.zeros(nv); row[npi:] = 1; Aeq.append(row); beq.append(1.0)

    def mcoef(i):
        """row vector giving m_i as a linear function of the variables (constant part returned separately)."""
        r = np.zeros(nv)
        const = 0.0
        if i == 0:
            return r, 1.0
        if mode == 'inner':
            r[npi:] = np.array(bgrid) ** i
        elif mode == 'outer':
            r[npi + i - 1] = 1.0
        return r, const

    for j in range(1, J + 1):
        row = np.zeros(nv)
        row[:npi] = [ff(v, j) for v in range(1, C + 1)]
        rhs_const = mu ** j
        rhs_lin = np.zeros(nv)
        for k in range(t + 1, j + 1):
            coef = factorial(j) / factorial(j - k) * L[k] * mu ** (j - k) * mu  # P_k = mu m_{k-1}
            r, c0 = mcoef(k - 1)
            rhs_lin += coef * r
            rhs_const += coef * c0
        if j < 2 * t:
            Aeq.append(row - rhs_lin); beq.append(rhs_const)
        else:
            B = comb(2 * t, t) / 2 * mu ** 2
            r_lo, c_lo = mcoef(2 * t - 2)
            r_hi, c_hi = mcoef(2 * t - 3)
            # row.pi - model <= B m_{2t-3}
            Aub.append(row - rhs_lin - B * r_hi); bub.append(rhs_const + B * c_hi)
            # model - B m_{2t-2} <= row.pi
            Aub.append(-(row - rhs_lin) - B * r_lo); bub.append(-rhs_const + B * c_lo)
    bounds = [(0, None)] * npi
    if mode == 'outer':
        bounds += [(0, 1)] * nm
        # Hausdorff: sum_r (-1)^r C(k,r) m_{i+r} >= 0
        for i in range(0, K + 1):
            for k in range(0, K + 1 - i):
                if i + k == 0:
                    continue
                row = np.zeros(nv); c0 = 0.0
                for r_ in range(k + 1):
                    rr, cc = mcoef(i + r_)
                    row += (-1) ** r_ * comb(k, r_) * rr
                    c0 += (-1) ** r_ * comb(k, r_) * cc
                Aub.append(-row); bub.append(c0)
    elif mode == 'inner':
        bounds += [(0, None)] * nm
    res = linprog(np.zeros(nv), A_ub=np.array(Aub) if Aub else None, b_ub=np.array(bub) if bub else None,
                  A_eq=np.array(Aeq), b_eq=np.array(beq), bounds=bounds, method='highs')
    feasible.last = res
    return res.status == 0


def intervals(mus, flags):
    out, start = [], None
    for m, f in zip(mus, flags):
        if f and start is None:
            start = m
        if not f and start is not None:
            out.append((start, prev)); start = None
        prev = m
    if start is not None:
        out.append((start, prev))
    return out


def main():
    t = int(sys.argv[1]); Cmax = int(sys.argv[2])
    step = float(sys.argv[3]) if len(sys.argv) > 3 else 0.01
    Jmax = int(sys.argv[4]) if len(sys.argv) > 4 else 2 * t
    bgrid = list(np.linspace(0, 1, 101))
    K = 2 * t + 2
    print('width t=%d: moments j <= %d (model), j = %d with additive term; mu step %.4f; using j <= %d' % (t, 2 * t - 1, 2 * t, step, Jmax))
    for C in range(3, Cmax + 1):
        mus = np.arange(1.0, C + 1e-9, step)
        row = []
        for mode in ('fractional', 'outer', 'inner'):
            flags = [feasible(t, C, mu, mode, bgrid, K, Jmax) for mu in mus]
            iv = intervals(mus, flags)
            row.append('%s: %s' % (mode, 'INFEASIBLE for all mu' if not iv else
                                    ' '.join('[%.3f,%.3f]' % a for a in iv)))
        print('C=%2d  ' % C + ' | '.join(row), flush=True)


if __name__ == '__main__':
    main()
