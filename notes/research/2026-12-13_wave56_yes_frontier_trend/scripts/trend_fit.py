"""Frontier fit: largest prime P(C) with a known (1..C)-set, vs C.

Models: (L) ln P = a + b C   (exponential frontier, i.e. best cap ~ ln p / b: logarithmic growth);
        (Q) ln P = a + b C + c C^2 (c > 0 would mean super-exponential frontier, the shape a bounded c(p) produces);
        (G) ln ln P = a + b ln C  (P = exp(A C^g); g > 1 super-exponential).
Error bars: OLS standard errors and leave-one-out (jackknife) spread.
Input data are hard-coded below with their source (repo records as of this wave + this wave's hits).
usage: python3 trend_fit.py
"""
import numpy as np

# C : largest prime with a known cap-C set (records table, OVERVIEW sec. 1/4 + W50 + this wave)
REC = {3: 3, 4: 11, 5: 43, 6: 79, 7: 197, 8: 571, 9: 1229, 10: 2593}   # 10: this wave (k = 1, p <= 4001 scan)
REC_CENS = {11: 3037}   # this wave; right-censored by the scan range p <= 4001 (not used in the fits)
# Singer-orbit-union family (k <= 3 orbits, |S| in [2p, 6p] for this wave, [2.5p, 6p] for W25b; W22C for C = 7):
# largest p with a family member of cap <= C, scan range p <= 2003 (k = 3) / 4001 (k <= 2)
FAM = {7: 191, 8: 571, 9: 643, 10: 2593}
# C : largest p such that EVERY prime <= p has a known cap-<=C set
ALL = {3: 3, 4: 11, 5: 43, 6: 71, 7: 149, 8: 347}
# first-moment model thresholds quoted in TRIED_LOG (W15/W22 first-moment entry): C=4..7
FM = {4: 11, 5: 31, 6: 79, 7: 181}

def ols(x, y):
    X = np.vstack([np.ones_like(x), x]).T
    beta, res, *_ = np.linalg.lstsq(X, y, rcond=None)
    n = len(x); r = y - X @ beta; s2 = r @ r / max(n - 2, 1)
    cov = s2 * np.linalg.inv(X.T @ X)
    return beta, np.sqrt(np.diag(cov)), r

def quad(x, y):
    X = np.vstack([np.ones_like(x), x, x * x]).T
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    n = len(x); r = y - X @ beta; s2 = r @ r / max(n - 3, 1)
    cov = s2 * np.linalg.inv(X.T @ X)
    return beta, np.sqrt(np.diag(cov))

def report(name, D, Cmin=4):
    C = np.array([c for c in sorted(D) if c >= Cmin], float); P = np.array([D[int(c)] for c in C], float)
    y = np.log(P)
    b, se, r = ols(C, y)
    jk = []
    for i in range(len(C)):
        mask = np.arange(len(C)) != i
        jk.append(ols(C[mask], y[mask])[0][1])
    jk = np.array(jk); n = len(C)
    jse = np.sqrt((n - 1) / n * ((jk - jk.mean()) ** 2).sum())
    print(f'{name}: C={C.astype(int).tolist()} P={P.astype(int).tolist()}')
    print(f'  (L) ln P = {b[0]:.2f} + {b[1]:.3f} C   (OLS se {se[1]:.3f}, jackknife se {jse:.3f}; LOO slopes {np.round(jk,3).tolist()})')
    print(f'      => best cap ~ {1/b[1]:.2f} ln p + {-b[0]/b[1]:.2f};   residuals {np.round(r,2).tolist()}')
    print(f'      successive ratios P(C+1)/P(C): {np.round(P[1:]/P[:-1],2).tolist()}')
    if n >= 4:
        q, qse = quad(C, y)
        print(f'  (Q) curvature c = {q[2]:+.3f} +- {qse[2]:.3f}  (c > 0: super-exponential frontier)')
        bg, seg, _ = ols(np.log(C), np.log(y))
        print(f'  (G) ln ln P = {bg[0]:.2f} + {bg[1]:.2f} ln C  (se {seg[1]:.2f}); g = 1 is exponential frontier')
    # extrapolation of the linear model
    for c in (10, 12):
        print(f'      model P({c}) ~ {np.exp(b[0] + b[1]*c):.0f}  (x/÷ {np.exp(2*se[1]*abs(c-C.mean())+2*np.sqrt((r@r)/max(n-2,1))):.1f} at ~2 se)')

if __name__ == '__main__':
    report('records P_max(C)', REC)
    report('records P_max(C), C>=5', REC, Cmin=5)
    report('all-primes frontier P_all(C)', ALL)
    report('first-moment model thresholds', FM)
    report('Singer k<=3 family frontier', FAM, Cmin=7)
    report('records P_max(C), C<=9 (pre-wave)', {c: v for c, v in REC.items() if c <= 9})
