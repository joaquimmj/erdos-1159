"""Chebotarev / Frobenius cycle-type statistics for Lemmas M1, M2 (and their failure in characteristic 3).

Runs ./cheb (compiled from cheb.c; path given by env CHEB, default ./cheb) for a list of
configurations and compares the joint law of (Fix, sign) of Frobenius over gamma in F_q^* with
  - the uniform law on S_t^k (prediction of Lemma M2 + Chebotarev, error O(t^k... / sqrt q)),
  - for the characteristic-3 two-graph pair, the uniform law on the coset {sgn g != sgn h} (r odd)
    or {sgn g == sgn h} (r even) of the index-2 subgroup of S_3 x S_3.
Also checks: the zero set of the discriminant is {w*/kappa} (Lemma M1 step 5), Fix and sign are
compatible with a cycle type, and sum_gamma Fix = q - 2 for every curve (exact identity).

usage: python3 run_cheb.py [quick|full]  (output to stdout)
"""
import itertools, math, os, random, subprocess, sys
from collections import Counter, defaultdict

CHEB = os.environ.get("CHEB", "./cheb")


def perm_fix_sign(t):
    law = Counter()
    for pm in itertools.permutations(range(t)):
        fix = sum(1 for i in range(t) if pm[i] == i)
        # sign via cycle count
        seen, cyc = [False] * t, 0
        for i in range(t):
            if not seen[i]:
                cyc += 1
                j = i
                while not seen[j]:
                    seen[j] = True
                    j = pm[j]
        sgn = 1 if (t - cyc) % 2 == 0 else -1
        law[(fix, sgn)] += 1
    tot = sum(law.values())
    return {k: v / tot for k, v in law.items()}


def run(p, r, s, t, logs):
    out = subprocess.run([CHEB, str(p), str(r), str(s), str(t)] + [str(x) for x in logs],
                         capture_output=True, text=True, check=True).stdout
    W, Z, H = {}, defaultdict(list), {}
    for line in out.split("\n"):
        f = line.split()
        if not f:
            continue
        if f[0] == "W":
            W[int(f[1])] = None if f[2] == "none" else int(f[2])
        elif f[0] == "Z":
            Z[int(f[1])].append(int(f[2]))
        elif f[0] == "H":
            H[int(f[1])] = int(f[2])
    return W, Z, H


def decode(code, k, t):
    R = 3 * (t + 1)
    res = []
    for _ in range(k):
        c = code % R
        code //= R
        fix, sc = divmod(c, 3)
        res.append((fix, {0: 0, 1: 1, 2: -1}[sc]))
    return tuple(res)


def tv(emp, exp):
    keys = set(emp) | set(exp)
    return 0.5 * sum(abs(emp.get(x, 0) - exp.get(x, 0)) for x in keys)


def random_baseline(exp, M, reps=30, seed=1):
    rng = random.Random(seed)
    keys = list(exp)
    w = [exp[x] for x in keys]
    vals = []
    for _ in range(reps):
        c = Counter(rng.choices(keys, w, k=M))
        vals.append(tv({x: c[x] / M for x in c}, exp))
    return sum(vals) / reps


def analyse(p, r, s, t, logs, label, alt=None):
    q = p ** r
    k = len(logs)
    W, Z, H = run(p, r, s, t, logs)
    single = perm_fix_sign(t)
    exp = {}
    for combo in itertools.product(single.items(), repeat=k):
        key = tuple(c[0] for c in combo)
        exp[key] = math.prod(c[1] for c in combo)
    emp_all = Counter()
    for code, cnt in H.items():
        emp_all[decode(code, k, t)] += cnt
    # remove gammas where some discriminant vanishes (branch points)
    good = {x: c for x, c in emp_all.items() if all(sg != 0 for _, sg in x)}
    M = sum(good.values())
    emp = {x: c / M for x, c in good.items()}
    # compatibility of (fix, sign) with S_t
    bad = [x for x in good if any(f not in [ff for (ff, sg2) in single if sg2 == sg] for f, sg in x)]
    # fix sums
    fixsum = [0] * k
    for x, c in emp_all.items():
        for l in range(k):
            fixsum[l] += x[l][0] * c
    # branch points
    zcheck = []
    for l in range(k):
        zset = sorted(Z.get(l, []))
        zcheck.append("ok" if (W[l] is None and not zset) or (W[l] is not None and zset == [W[l]])
                      else f"MISMATCH Z={zset} W={W[l]}")
    # sign correlations
    corr = {}
    for a, b in itertools.combinations(range(k), 2):
        corr[(a, b)] = sum(x[a][1] * x[b][1] * c for x, c in good.items()) / M
    d = tv(emp, exp)
    base = random_baseline(exp, M)
    line = (f"{label:34s} q={q:6d} (s,t)=({s},{t}) k={k} N={M:6d} TV(S_t^k)={d:.4f} "
            f"rand-baseline={base:.4f} ratio={d / base:5.2f}")
    if corr:
        line += " sgncorr=" + ",".join(f"{v:+.3f}" for v in corr.values())
    line += f" fixsum={fixsum} (q-2={q - 2}) branch={'/'.join(zcheck)} incompatible={len(bad)}"
    if alt is not None:
        expA = alt(exp)
        line += f" TV(alt)={tv(emp, expA):.4f}"
    print(line, flush=True)
    return d, base, corr


def coset_law(opposite):
    def f(exp):
        sub = {x: v for x, v in exp.items() if (x[0][1] != x[1][1]) == opposite}
        z = sum(sub.values())
        return {x: v / z for x, v in sub.items()}
    return f


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "quick"
    rng = random.Random(20261213)
    primes = [1009, 4001, 10007] + ([30011] if mode == "full" else [])
    widths = [(1, 2), (1, 3), (2, 3), (1, 4), (3, 4), (1, 5), (2, 5)]
    print("# Part 1: primes, random curves (Lemma M2 prediction: uniform on S_t^k)")
    for p in primes:
        for (s, t) in widths:
            for k in (1, 2, 3):
                if k == 3 and p > 10007:
                    continue
                logs = rng.sample(range(p - 1), k)
                analyse(p, 1, s, t, logs, f"random kappas")
    print("# Part 2: primes, structured pairs (kappa = +-1; ratio of order 3; s = 2 with kappa non-square)")
    for p in (4001, 10007):
        n = p - 1
        for (s, t) in [(1, 3), (2, 3), (1, 5), (2, 5)]:
            analyse(p, 1, s, t, [0, n // 2], "kappa = +1, -1")
            if n % 3 == 0:
                analyse(p, 1, s, t, [0, n // 3, 2 * n // 3], "kappa = 1, w, w^2 (w^3=1)")
            analyse(p, 1, s, t, [1, 3], "kappa = g, g^3 (non-squares)")
    print("# Part 3: characteristic 3 (q = 3^r). (1,3): p | t, Lemma M1 hypothesis fails")
    for r in (2, 3, 4, 5, 6, 7, 8):
        q = 3 ** r
        n = q - 1
        opp = (r % 2 == 1)
        analyse(3, r, 1, 3, [0], f"(1,3) single curve r={r}")
        analyse(3, r, 1, 3, [0, n // 2], f"(1,3) two-graph +-1 r={r}", alt=coset_law(opp))
        a, b = rng.sample(range(n), 2)
        analyse(3, r, 1, 3, [a, b], f"(1,3) random pair r={r}", alt=coset_law((a - b) % 2 == 1))
    print("# Part 4: characteristic 3, widths with 3 not dividing s t (t-s): Lemmas M1, M2 should hold")
    for r in (3, 5, 7, 8):
        q = 3 ** r
        n = q - 1
        for (s, t) in [(1, 2), (1, 5), (2, 5)]:
            analyse(3, r, s, t, [0, n // 2], f"({s},{t}) +-1 r={r}")
        analyse(3, r, 1, 4, [0, n // 2], f"(1,4) +-1 r={r} [3 | t-s]")
        analyse(3, r, 1, 4, [0], f"(1,4) single r={r} [3 | t-s]")
    print("# Part 5: characteristic 5, (1,5) (p | t) and (1,3), (2,3) (p does not divide s t (t-s))")
    for r in (2, 3, 4, 5):
        q = 5 ** r
        n = q - 1
        analyse(5, r, 1, 5, [0, n // 2], f"(1,5) +-1 r={r} [5 | t]")
        analyse(5, r, 1, 5, [0], f"(1,5) single r={r} [5 | t]")
        analyse(5, r, 1, 3, [0, n // 2], f"(1,3) +-1 r={r}")


if __name__ == "__main__":
    main()
