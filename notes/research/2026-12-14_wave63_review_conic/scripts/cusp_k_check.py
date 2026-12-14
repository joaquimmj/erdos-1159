"""Numerical check of the random-comparison Theorem 2 of cusp_modes.md (external notes
research/alteration, fc1a5e3). Re-implements the matrix M_psi(s,t) of that note
(rows s with #{x : x^3 = s(x+1)} in {0,3}; columns t in G minus {1}; entry
sum_{x : t x^3 = s(x+1)} psi(x)) and K = M* M / p.
Checks: (i) diag K = 1/2 + O(p^-1/2), offdiag = O(p^-1/2) (reports sqrt(p)*max);
(ii) lambda_min of random k-principal submatrices, k = floor(p^(2/3)), all psi;
(iii) an adversarial greedy k-subset minimising lambda_min for the worst psi, to show
what the random statement does NOT control.
Usage: python3 -B cusp_k_check.py
"""
import numpy as np

rng = np.random.default_rng(3)


def setup(p):
    n = p - 1
    g = next(a for a in range(2, p) if len({pow(a, i, p) for i in range(n)}) == n)
    powers = np.array([pow(g, i, p) for i in range(n)])
    log = np.zeros(p, dtype=int); log[powers] = np.arange(n)
    inv1 = np.array([pow(int(x) + 1, -1, p) if x != p - 1 else 0 for x in powers])
    good = np.flatnonzero(powers != p - 1)
    bins = log[(powers.astype(object) ** 3 * inv1 % p).astype(int)]
    N = np.bincount(bins[good], minlength=n)
    rows = np.flatnonzero((N == 0) | (N == 3))
    labels = np.array([t for t in range(2, p)])

    def matrix(k):
        w = np.exp(2j * np.pi * k * good / n)
        f = np.zeros(n, dtype=complex); np.add.at(f, bins[good], w)
        return f[(rows[:, None] - log[labels][None, :]) % n]
    return rows, labels, matrix


def main():
    for p in (101, 211, 401, 809):
        rows, labels, matrix = setup(p)
        n = p - 1; kk = int(p ** (2 / 3))
        dmax = 0; omax = 0; worst_rand = 9; worst_k = None
        Ks = {}
        for k in range(1, n // 2 + 1):
            M = matrix(k); K = (M.conj().T @ M) / p
            d = np.real(np.diag(K))
            dmax = max(dmax, float(np.max(abs(d - 0.5))))
            O = K - np.diag(np.diag(K))
            omax = max(omax, float(np.max(abs(O))))
            Ks[k] = K
        # random subsets
        lam_rand = []
        for trial in range(20):
            J = rng.choice(len(labels), kk, replace=False)
            lm = min(np.linalg.eigvalsh(Ks[k][np.ix_(J, J)])[0] for k in Ks)
            lam_rand.append(lm)
        # adversarial greedy for a few psi
        adv = 9
        for k in list(Ks)[:6] + [n // 2]:
            K = Ks[k]
            # greedy: grow J choosing the label that minimises lambda_min (restricted pool for speed)
            J = [int(np.argmin(np.real(np.diag(K))))]
            pool = list(range(len(labels)))
            while len(J) < kk:
                cand = rng.choice(pool, size=min(60, len(pool)), replace=False)
                best = None
                for c in cand:
                    if c in J:
                        continue
                    lm = np.linalg.eigvalsh(K[np.ix_(J + [c], J + [c])])[0]
                    if best is None or lm < best[0]:
                        best = (lm, int(c))
                J.append(best[1])
            adv = min(adv, best[0])
        print(f"p={p} rows={len(rows)} cols={len(labels)} k=p^(2/3)={kk}: max|K_tt-1/2|*sqrt(p)={dmax*np.sqrt(p):.2f} "
              f"max|K_tu|*sqrt(p)={omax*np.sqrt(p):.2f}  random: min lambda_min over 20 subsets x all psi = {min(lam_rand):.3f}  "
              f"greedy-adversarial (7 psi, sampled pool) lambda_min = {adv:.3f}", flush=True)


if __name__ == '__main__':
    main()
