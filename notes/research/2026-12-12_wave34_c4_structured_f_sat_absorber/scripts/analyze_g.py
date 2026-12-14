"""Structure tests for the absorber g of fixed-f solutions (prime q only).
For each solution record (jsonl from run_ls.py / fixedf.py) report:
  * deg_g : degree of the Lagrange interpolant of g on its defined columns (random data: = #defined - 1)
  * best agreement of g with nu*f(alpha x + beta) (+ c)  over nu, alpha != 0, beta, c  [tests g = nu f o affine]
  * best agreement of g with a polynomial of degree <= 3 through 4 of its points (sampled)  [small-degree g]
  * mu_r tests (r | q-1, r in 2..6): fraction of x with g(zeta x) = zeta^k g(x) for best k, and best per-coset
    fit g = c_i f on each coset of mu_r (fraction of defined columns explained)
  * random baseline: the same statistics for a uniformly random partial function with the same domain.
usage: python3 analyze_g.py sols.jsonl [maxrecords]"""
import sys, json, random, itertools


def interp_degree(pts, p):
    # Newton divided differences mod p
    xs = [x for x, _ in pts]
    coef = [y for _, y in pts]
    n = len(pts)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) * pow((xs[i] - xs[i - j]) % p, p - 2, p) % p
    d = n - 1
    # degree of Newton form = largest i with coef[i] != 0
    while d > 0 and coef[d] == 0:
        d -= 1
    return d


def best_affine(g, f, p):
    best = 0
    dom = list(g)
    for al in range(1, p):
        for be in range(p):
            fx = {x: f[(al * x + be) % p] for x in dom}
            # g(x) = nu*fx + c : count best (nu, c) by voting over pairs is p^2; do nu loop
            for nu in range(p):
                votes = {}
                for x in dom:
                    c = (g[x] - nu * fx[x]) % p
                    votes[c] = votes.get(c, 0) + 1
                m = max(votes.values())
                if m > best:
                    best = m
    return best


def best_lowdeg(g, p, deg=3, trials=3000, rng=None):
    rng = rng or random.Random(0)
    dom = list(g)
    best = 0
    for _ in range(trials):
        sub = rng.sample(dom, deg + 1)
        # Lagrange interpolation evaluate on dom
        cnt = 0
        for x in dom:
            v = 0
            for i, xi in enumerate(sub):
                num, den = 1, 1
                for j, xj in enumerate(sub):
                    if i != j:
                        num = num * (x - xj) % p
                        den = den * (xi - xj) % p
                v = (v + g[xi] * num * pow(den, p - 2, p)) % p
            cnt += v == g[x]
        best = max(best, cnt)
    return best


def prim_root(p):
    fac = [d for d in range(2, p) if (p - 1) % d == 0 and all(d % e for e in range(2, d))]
    for g0 in range(2, p):
        if all(pow(g0, (p - 1) // d, p) != 1 for d in fac):
            return g0


def mu_tests(g, f, p):
    out = {}
    w = prim_root(p)
    for r in range(2, 7):
        if (p - 1) % r:
            continue
        z = pow(w, (p - 1) // r, p)
        bestk = 0
        for k in range(r):
            zk = pow(z, k, p)
            c = sum(1 for x in g if x and (z * x) % p in g and g[(z * x) % p] == zk * g[x] % p)
            bestk = max(bestk, c)
        # per-coset fit g = c_i * f on coset i (cosets of mu_r in F_p^*); count explained columns
        expl = 0
        seen = set()
        for x0 in range(1, p):
            if x0 in seen:
                continue
            coset = [x0 * pow(z, j, p) % p for j in range(r)]
            seen.update(coset)
            votes = {}
            for x in coset:
                if x in g and f[x]:
                    c = g[x] * pow(f[x], p - 2, p) % p
                    votes[c] = votes.get(c, 0) + 1
            expl += max(votes.values()) if votes else 0
        out[r] = (bestk, expl)
    return out


def stats(g, f, p, rng):
    return {"n_def": len(g), "deg_g": interp_degree(sorted(g.items()), p),
            "affine_fit": best_affine(g, f, p) if p <= 31 else None,
            "deg3_fit": best_lowdeg(g, p, 3, 400, rng),
            "mu": mu_tests(g, f, p)}


if __name__ == "__main__":
    fn = sys.argv[1]
    mx = int(sys.argv[2]) if len(sys.argv) > 2 else 99
    rng = random.Random(1)
    k = 0
    for line in open(fn):
        r = json.loads(line)
        if r.get("res") not in ("SOLVED", "SAT") or "g" not in r:
            continue
        k += 1
        if k > mx:
            break
        p = r["q"]
        f = r["f_vals"]
        g = {int(a): b for a, b in r["g"].items()}
        s = stats(g, f, p, rng)
        gr = {x: rng.randrange(p) for x in g}
        sr = stats(gr, f, p, rng)
        print(json.dumps({"q": p, "f": r["f"], "C": r["C"], "|I|": len(r["I"]), "g": s, "random_same_domain": sr}))
