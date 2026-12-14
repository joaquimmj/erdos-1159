"""Representations of cyclic torus subgroups as H^{(e)}_{s',t'} (all coordinate permutations, all unit multiples,
all integer lifts), over F_q, q = 3^r.  Checks:
 (1) K = H_{1,3}^{(e)}, every e | n: every tame representation (3 does not divide s't'(t'-s')) has t' > n/(3e);
 (2) every cyclic K <= Stab_T(S_r) = {diag(a, +-a^3)}: every tame representation has e*t' >= n/6;
 (3) least widths for H_{1,5}, H_{2,5} (e = 1) at q = 27, 243."""
import sys, math, itertools

PERMS = list(itertools.permutations(range(3)))

def rep_residues(v, n):
    """v = (x, y) exponent generator mod n.  Returns m, e and the set of (s mod m, t mod m) with
    diag(g^{e s}, g^{e t}, 1) generating a coordinate permutation of <diag(g^x, g^y, 1)>."""
    x, y = v[0] % n, v[1] % n
    d = math.gcd(math.gcd(x, y), n); m = n // d; e = d
    R = set()
    trip = (x, y, 0)
    units = [w for w in range(1, m + 1) if math.gcd(w, m) == 1] if m > 1 else [1]
    for P in PERMS:
        a = [trip[P[0]], trip[P[1]], trip[P[2]]]
        bx, by = (a[0] - a[2]) % n, (a[1] - a[2]) % n     # both divisible by e
        for w in units:
            R.add(((w * bx // e) % m if m > 1 else 0, (w * by // e) % m if m > 1 else 0))
    return m, e, R

def least_widths(R, m, p, tmax):
    best_any, best_tame, arg_tame = None, None, None
    for (sg, tg) in R:
        for tp in range(tg if tg > 0 else m, tmax + 1, m):
            for sp_ in range(sg if sg > 0 else m, tp, m):
                if math.gcd(sp_, tp) != 1:
                    continue
                if best_any is None or tp < best_any:
                    best_any = tp
                if (sp_ * tp * (tp - sp_)) % p and (best_tame is None or tp < best_tame):
                    best_tame, arg_tame = tp, (sp_, tp)
                break
    return best_any, best_tame, arg_tame

def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]

def main(rs=(2, 3, 4, 5, 6, 7), stab_rs=(2, 3, 4, 5, 6)):
    p = 3
    print("(1) K = H_{1,3}^{(e)}: least width, least tame width t', bound n/(3e)")
    for r in rs:
        q = p ** r; n = q - 1; ok = True; rows = []
        for e in divisors(n):
            m, ee, R = rep_residues((e, 3 * e), n)
            assert ee == e
            a, b, arg = least_widths(R, m, p, 3 * m + 6)
            cond = (b is None) or (b > n / (3 * e))
            ok &= cond
            rows.append((e, m, a, b, arg, n / (3 * e)))
        print(f" q={q}: all e | n satisfy t'_tame > n/(3e): {ok}")
        for (e, m, a, b, arg, bd) in rows[:6] + ([rows[-1]] if len(rows) > 6 else []):
            print(f"    e={e:5d} |K|={m:5d} least width={a}  least tame width={b} {arg}  n/(3e)={bd:.2f}")
    print("\n(2) all cyclic K <= Stab_T(S_r) = {diag(a, +-a^3)}: min over K and tame reps of e*t' vs n/6 and n/3")
    for r in stab_rs:
        q = p ** r; n = q - 1; seen = {}; worst = None
        for x in range(n):
            for dl in (0, 1):
                v = (x, (3 * x + dl * n // 2) % n)
                m, e, R = rep_residues(v, n)
                key = (m, min(R))
                if key in seen:
                    continue
                if m == 1:
                    continue
                a, b, arg = least_widths(R, m, p, 3 * m + 6)
                seen[key] = (e, b, arg, v)
                if b is not None and (worst is None or e * b < worst[0]):
                    worst = (e * b, e, b, arg, v)
        print(f" q={q}: {len(seen)} cyclic subgroups; min e*t'_tame = {worst[0]} (e={worst[1]}, t'={worst[2]}, "
              f"rep {worst[3]}, generator exponents {worst[4]}); n/6 = {n/6:.2f}, n/3 = {n/3:.2f}; "
              f">= n/6: {worst[0] >= n/6}")
    print("\n(3) e = 1 groups H_{1,5}, H_{2,5}: least width / least tame width")
    for r in (3, 5):
        q = p ** r; n = q - 1
        for v in ((1, 5), (2, 5), (1, 3)):
            m, e, R = rep_residues(v, n)
            a, b, arg = least_widths(R, m, p, 3 * m + 6)
            print(f"  q={q} H_{v}: e={e} least width={a}, least tame width={b} {arg}")

if __name__ == "__main__":
    main()
