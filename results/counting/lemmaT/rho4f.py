"""rho_4 = 0  <=>  P4 == F(P1,P2,P3) (mod 13), P_k = sum_c n(c) c^k (power sums of the line-size multiset of a pencil).
F: pi_k = P_k/3, e1 = pi1, e2 = (pi1^2 - pi2)/2, e3 = (pi1^3 - 3 pi1 pi2 + 2 pi3)/6, pi4 = e1 pi3 - e2 pi2 + e3 pi1,
F = 3 pi4.  Self-test against rho.py (G - K^3) on random size vectors."""
p = 13
iv = lambda x: pow(x % p, p-2, p)
def F(P1, P2, P3):
    a1, a2, a3 = P1*iv(3) % p, P2*iv(3) % p, P3*iv(3) % p
    e1 = a1; e2 = (a1*a1 - a2)*iv(2) % p; e3 = (a1**3 - 3*a1*a2 + 2*a3)*iv(6) % p
    return 3*(e1*a3 - e2*a2 + e3*a1) % p
if __name__ == '__main__':
    import random, sys; sys.path.insert(0, '.'); from rho import rho
    rnd = random.Random(5); agree = zeros = 0
    for t in range(4000):
        while True:
            n = [rnd.randrange(5) for _ in range(p)]
            if sum(n) == 22: break
        P = [sum(n[c]*pow(c, k, p) for c in range(p)) % p for k in range(5)]
        a = (P[4] == F(P[1], P[2], P[3])); b = (rho(n)[0] == 0)
        assert a == b, (n, P); zeros += a
    print('rho4f self-test OK: 4000 random pencils, rho4=0 in', zeros)
