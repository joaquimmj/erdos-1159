"""Tests of the general (any intersection sizes) parts of Lemma P and Lemma Delta on random minimal blocking sets.
Lemma P (general): P essential point of a blocking set S, e = |S|-p-1, mu_j = #lines through P with |l cap S| >= j+1:
  mu_1 <= e+1;  mu_2 <= e if p does not divide e, else (mu_2 <= e-1 or mu_1 = mu_2);
  mu_3 <= e-1 if p does not divide e(e-1), else (mu_3 <= e-2 or mu_2 = mu_3).
Lemma Delta (core): for a line L with w = |L cap S| >= 1 and 0 <= e = |S|-w-p <= p-2, G as in NOTE.md:
  deg Disc_X(G) <= e(e-1); if Disc != 0 then for m in M ord_m Disc >= sum_c (e_m(c)-1)_+ .
usage: python3 test_random.py p n_sets seed"""
import sys, random
from geom import *
from check_real import frame, apply

def random_minimal_blocking(p, rng, pts, lines_through, pts_on):
    if rng.random() < 0.7:  # a line minus k points, then repaired: gives smaller minimal blocking sets
        L0 = rng.choice(pts); S = set(rng.sample(pts_on[L0], p + 1 - rng.randint(1, (p + 1) // 2)))
    else:
        S = set(rng.sample(pts, rng.randint(p + 2, 2 * p + 4)))
    while True:
        unb = [L for L in pts if not any(P in S for P in pts_on[L])]
        if not unb: break
        cand = [P for P in pts if P not in S]  # greedy-random: a point blocking many unblocked lines
        best = max(cand, key=lambda P: (sum(1 for L in lines_through[P] if L in unb), rng.random()))
        S.add(best if rng.random() < 0.8 else rng.choice(pts_on[rng.choice(unb)]))
    order = list(S); rng.shuffle(order)
    for P in order:  # drop inessential points
        if all(sum(1 for Q in pts_on[L] if Q in S) >= 2 for L in lines_through[P]): S.discard(P)
    return S

def main(p, n, seed):
    rng = random.Random(seed)
    pts = points(p)
    pts_on = {L: [P for P in pts if on(L, P, p)] for L in pts}
    lines_through = {P: [L for L in pts if on(L, P, p)] for P in pts}
    nP = nPnontriv = nD = nDnz = 0; sizes = []
    for it in range(n):
        S = random_minimal_blocking(p, rng, pts, lines_through, pts_on); s = len(S); sizes.append(s)
        size = {L: sum(1 for P in pts_on[L] if P in S) for L in pts}
        e = s - p - 1
        for P in S:
            ks = [size[L] for L in lines_through[P]]
            assert 1 in ks  # minimal
            mu = [sum(1 for k in ks if k >= j + 1) for j in (1, 2, 3)]
            assert mu[0] <= e + 1
            assert (mu[1] <= e) if e % p else (mu[1] <= e - 1 or mu[0] == mu[1])
            assert (mu[2] <= e - 1) if (e * (e - 1)) % p else (mu[2] <= e - 2 or mu[1] == mu[2])
            nP += 1; nPnontriv += e <= p - 2
        for L in rng.sample(pts, 6):
            w = size[L]; ew = s - w - p
            if not (w >= 1 and 0 <= ew <= p - 2): continue
            V = next(R for R in pts_on[L] if R in S); U = next(R for R in pts_on[L] if R != V)
            O = next(R for R in pts if not on(L, R, p))
            M = frame([U, V, O], p)
            A = []
            for B in S:
                b = apply(M, B, p)
                if b[2]: zi = pow(b[2], -1, p); A.append((b[0] * zi % p, b[1] * zi % p))
            R = [[1]]
            for a_, b_ in A:
                lin = trim([(-b_) % p, a_ % p]); new = [[] for _ in range(len(R) + 1)]
                for i, c in enumerate(R):
                    new[i + 1] = padd(new[i + 1], c, p); new[i] = padd(new[i], pmul(c, lin, p), p)
                R = new
            G = R[p:p + ew + 1]
            Sm = {apply(M, B, p) for B in S}
            Mdir = [m for m in range(p) if norm((1, m, 0), p) not in Sm]
            GX = [pmul([i], G[i], p) for i in range(1, ew + 1)]
            D = resultant(G, GX, p) if ew >= 2 else [1]
            assert len(D) - 1 <= ew * (ew - 1)
            nD += 1
            if not D: continue
            nDnz += 1
            for m in Mdir:
                cnt = [sum(1 for a_, b_ in A if (b_ - m * a_) % p == c) for c in range(p)]
                assert min(cnt) >= 1
                assert ordat(D, m, p) >= sum(max(k - 2, 0) for k in cnt)
    print(f'p={p}: {n} random minimal blocking sets, sizes {min(sizes)}..{max(sizes)}; Lemma P on {nP} points '
          f'({nPnontriv} with e <= p-2); Delta core on {nD} lines ({nDnz} with Disc != 0): all assertions pass')

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
