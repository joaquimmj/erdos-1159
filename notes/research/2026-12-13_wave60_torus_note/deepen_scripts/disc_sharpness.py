"""Sharpness of the hypothesis char F_q not dividing s t (t-s).
Part A (exact, sympy): disc_a P_kappa = monomial * [t^t * (...)gamma  - (-1)^t (t-s)^{t-s} s^s] ; for p | s t (t-s)
   the reduction mod p is c * kappa^a * gamma^b ; report b mod 2 (odd: shared quadratic resolvent; even: group in A_t).
Part B (numeric, own GF + distinct-degree factorisation): Frobenius signs over all gamma in F_q^*.
Part C (numeric): tame cases with p < t, joint cycle-type law of two curves vs uniform S_t x S_t (TV)."""
import sys, math, itertools, collections
import sympy as sp
from ff import GF
from polyff import cycle_type

def params(s, t):
    v = pow(s, -1, t); u = (s * v - 1) // t
    up = pow(t - s, -1, t); vp = (up * (t - s) - 1) // t
    assert s * v - t * u == 1 and up * (t - s) - vp * t == 1
    return u, v, up, vp

def partA(maxt=8, primes=(2, 3, 5, 7)):
    a, K, G = sp.symbols('a kappa gamma')
    print("Part A: discriminant of P_kappa(a) = kappa^v a^t - kappa^u gamma^v' a^s - gamma^u' (exact)")
    rows = []
    for t in range(2, maxt + 1):
        for s in range(1, t):
            if math.gcd(s, t) != 1:
                continue
            u, v, up, vp = params(s, t)
            P = K**v * a**t - K**u * G**vp * a**s - G**up
            D = sp.factor(sp.discriminant(P, a))
            # check: zero set in gamma (char 0) is gamma = w*/kappa
            wstar = sp.Rational((-1) ** (t - s) * s**s * (t - s) ** (t - s), t**t)
            assert sp.simplify(sp.discriminant(P, a).subs(G, wstar / K)) == 0
            for p in primes:
                if (s * t * (t - s)) % p:
                    continue
                Dp = sp.Poly(sp.expand(sp.discriminant(P, a)), K, G, modulus=p)
                terms = Dp.terms()
                assert len(terms) == 1, (s, t, p, terms)
                (ea, eb), c = terms[0]
                which = 's' if s % p == 0 else ('t' if t % p == 0 else 't-s')
                verdict = "b odd: every N_kappa contains Fbar(sqrt(gamma)) -> M2 fails" if eb % 2 else \
                          "b even: disc square in L -> group in A_t -> M1 fails"
                rows.append((s, t, p, which, ea, eb))
                print(f"  (s,t)=({s},{t}) p={p} (p | {which}): disc = {c} * kappa^{ea} * gamma^{eb}  -> {verdict}")
    return rows

def signs(F, s, t, kap):
    u, v, up, vp = params(s, t)
    out = {}
    for k in range(F.n):
        gm = F.g(k)
        # coefficients low->high of kappa^v a^t - kappa^u gamma^v' a^s - gamma^u'
        P = [0] * (t + 1)
        P[t] = F.pw(kap, v)
        P[s] = F.neg(F.mul(F.pw(kap, u), F.pw(gm, vp)))
        P[0] = F.add(P[0], F.neg(F.pw(gm, up)))
        ct = cycle_type(F, P)
        out[gm] = (ct, (-1) ** (t - len(ct)))
    return out

def partB(cases):
    print("\nPart B: Frobenius signs over gamma in F_q^* (distinct-degree factorisation, independent of Part A)")
    for (p, r, s, t) in cases:
        F = GF(p, r)
        k1, k2 = 1, F.g(1)
        S1 = signs(F, s, t, k1); S2 = signs(F, s, t, k2)
        prod = collections.Counter(S1[g][1] * S2[g][1] for g in S1)
        one = collections.Counter(S1[g][1] for g in S1)
        print(f"  q={p}^{r}={F.q} (s,t)=({s},{t}): sign(kappa=1) values {dict(one)}; "
              f"sign(1)*sign(g) values {dict(prod)}")

def sym_law(t):
    law = collections.Counter()
    for perm in itertools.permutations(range(t)):
        seen = set(); ct = []
        for i in range(t):
            if i in seen: continue
            j = i; L = 0
            while j not in seen:
                seen.add(j); j = perm[j]; L += 1
            ct.append(L)
        law[tuple(sorted(ct))] += 1
    tot = sum(law.values())
    return {k: v / tot for k, v in law.items()}

def partC(cases):
    print("\nPart C: tame cases (p does not divide st(t-s)), two curves, joint cycle-type law vs S_t x S_t")
    for (p, r, s, t) in cases:
        F = GF(p, r)
        k1, k2 = 1, F.g(1)
        S1 = signs(F, s, t, k1); S2 = signs(F, s, t, k2)
        emp = collections.Counter((S1[g][0], S2[g][0]) for g in S1 if sum(S1[g][0]) == t and sum(S2[g][0]) == t)
        N = sum(emp.values())
        L = sym_law(t)
        pred = {(a, b): L[a] * L[b] for a in L for b in L}
        tv = 0.5 * sum(abs(emp.get(k, 0) / N - pred.get(k, 0)) for k in set(pred) | set(emp))
        sc = sum(S1[g][1] * S2[g][1] for g in S1) / len(S1)
        import random
        random.seed(1)
        keys = list(pred); wts = [pred[k] for k in keys]; base = []
        for _ in range(30):
            smp = collections.Counter(random.choices(keys, wts, k=N))
            base.append(0.5 * sum(abs(smp.get(k, 0) / N - pred[k]) for k in keys))
        bl = sum(base) / len(base)
        print(f"  q={p}^{r}={F.q} (s,t)=({s},{t}): N={N}, TV(joint, S_t^2)={tv:.4f}, sign correlation={sc:+.4f}, "
              f"random-sample baseline TV={bl:.4f}, ratio={tv/bl:.2f}")

if __name__ == "__main__":
    partA()
    partB([(3, 5, 1, 3), (3, 4, 1, 3), (3, 5, 3, 4), (3, 4, 3, 4), (3, 5, 1, 4), (3, 4, 2, 5), (5, 3, 1, 5),
           (5, 3, 2, 5), (3, 5, 3, 5), (5, 3, 5, 6), (3, 4, 1, 6)])
    partC([(3, 6, 1, 5), (3, 6, 2, 7), (5, 4, 3, 7), (7, 3, 3, 8), (3, 6, 1, 2)])
