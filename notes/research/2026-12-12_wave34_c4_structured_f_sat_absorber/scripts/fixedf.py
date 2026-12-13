"""Hybrid two-graph SAT ('fixedf' mode): fix a structured f : F_q -> F_q, solve for g by SAT.

S = graph(f) u graph(g) u I, with g : F_q -> F_q u {bot} (one-hot columns, at most one extra
point per vertical line) and I a subset of the line at infinity.  Requirements:
  * every line L with a(L) = |graph(f) n L| = 0 meets graph(g) u I   (at-least-one clauses)
  * a(L) + |(graph(g) u I) n L| <= C for every line L              (sequential counters)
Point indices: affine (x,y) -> x*q+y ; (1:m:0) -> q*q+m ; (0:1:0) -> q*q+q.
Field elements 0..q-1 as in gf.py (for q prime: ordinary residues).

Usage (one instance per process; enforce wall time with an outer `timeout`, the CaDiCaL
interrupt is not reliable):
  python3 fixedf.py q FNAME C [seed] [--noinf] [--out FILE]
FNAME in: sq cube inv pow<r> D3 D5 rand<a> (rand<a> = random function whose graph has max
line load exactly a, found by min-conflicts local search with the given seed) none (= plain
unrestricted cap-C blocking-set search, baseline).
Prints one JSON line."""
import sys, json, time, random
import numpy as np
from gf import GF


def field(q):
    p = q
    r = 1
    for pp in range(2, q + 1):
        if q % pp == 0:
            p = pp
            break
    while p ** r < q:
        r += 1
    assert p ** r == q
    return GF(p, r)


def plane(F):
    q = F.q
    A, M = F.ADD, F.MUL
    L = []
    for m in range(q):
        for b in range(q):
            L.append([x * q + int(A[M[m, x], b]) for x in range(q)] + [q * q + m])
    for c in range(q):
        L.append([c * q + y for y in range(q)] + [q * q + q])
    L.append([q * q + m for m in range(q + 1)])
    return L


def poly(F, coeffs):
    """coeffs: list of integer coefficients (low -> high), reduced mod p into the prime field."""
    q, p = F.q, F.p
    out = []
    for x in range(q):
        acc, xp = 0, 1
        for c in coeffs:
            c %= p
            if c:
                term = xp
                for _ in range(c - 1):
                    term = int(F.ADD[term, xp])
                acc = int(F.ADD[acc, term])
            xp = int(F.MUL[xp, x])
        out.append(acc)
    return out


def make_f(F, name, seed=0):
    q = F.q
    if name == "sq":
        return [int(F.MUL[x, x]) for x in range(q)]
    if name == "cube":
        return [int(F.MUL[F.MUL[x, x], x]) for x in range(q)]
    if name == "inv":
        return [int(F.INV[x]) if x else 0 for x in range(q)]
    if name.startswith("pow"):
        r = int(name[3:])
        return [F.pow(x, r) if x else 0 for x in range(q)]
    if name == "D3":
        return poly(F, [0, -3, 0, 1])
    if name == "D5":
        return poly(F, [0, 5, 0, -5, 0, 1])
    if name.startswith("rand"):
        return rand_f(F, int(name[4:]), seed)
    raise ValueError(name)


def graph_loads(F, f, L):
    q = F.q
    pts = set(x * q + f[x] for x in range(q))
    return [sum(1 for i in ln if i in pts) for ln in L]


def rand_f(F, a, seed, maxit=2_000_000):
    """Random f with max affine-line load exactly a (min-conflicts on the excess sum (load-a)_+)."""
    rng = random.Random(seed)
    q = F.q
    A, M, S = F.ADD, F.MUL, F.SUB
    # line id of non-vertical line through (x,y) with slope m: b = y - m x  -> id m*q+b
    load = np.zeros(q * q, dtype=np.int64)
    f = [rng.randrange(q) for _ in range(q)]

    def lids(x, y):
        return [m * q + int(S[y, M[m, x]]) for m in range(q)]
    for x in range(q):
        for l in lids(x, f[x]):
            load[l] += 1

    def exc():
        return int(np.maximum(load - a, 0).sum())
    E = exc()
    it = 0
    while it < maxit:
        it += 1
        if E == 0:
            break
        # pick a column on an overloaded line
        bad = [x for x in range(q) if any(load[l] > a for l in lids(x, f[x]))]
        x = rng.choice(bad)
        old = lids(x, f[x])
        for l in old:
            load[l] -= 1
        best, bv = [], None
        for y in range(q):
            v = sum(1 for l in lids(x, y) if load[l] >= a)
            if bv is None or v < bv:
                best, bv = [y], v
            elif v == bv:
                best.append(y)
        y = rng.choice(best) if rng.random() > 0.05 else rng.randrange(q)
        f[x] = y
        for l in lids(x, y):
            load[l] += 1
        E = exc()
    assert E == 0, "no random f of cap a found"
    if load.max() < a:  # want exactly a; perturb would be needed, accept and report
        pass
    return f


def build_cnf(F, f, C, use_inf=True):
    from pysat.card import CardEnc, EncType
    from pysat.formula import IDPool
    q = F.q
    L = plane(F)
    N = q * q + q + 1
    fixed = set(x * q + f[x] for x in range(q)) if f is not None else set()
    free = [i for i in range(N) if i not in fixed and (use_inf or i < q * q)]
    var = {i: k + 1 for k, i in enumerate(free)}
    pool = IDPool(start_from=len(free) + 1)
    cls = []
    a_list = []
    for ln in L:
        a = sum(1 for i in ln if i in fixed)
        a_list.append(a)
        if a > C:
            return None, None, a_list, "a>C"
        lits = [var[i] for i in ln if i in var]
        if a == 0:
            if not lits:
                return None, None, a_list, "unblockable"
            cls.append(lits)
        if len(lits) > C - a:
            if C - a == 0:
                cls += [[-v] for v in lits]
            else:
                cls += CardEnc.atmost(lits, bound=C - a, vpool=pool, encoding=EncType.seqcounter).clauses
    if f is not None:  # one-hot columns: at most one g-point per vertical line
        for x in range(q):
            lits = [var[x * q + y] for y in range(q) if x * q + y in var]
            cls += CardEnc.atmost(lits, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses
    return cls, var, a_list, None


def verify(F, S, C):
    L = plane(F)
    Sset = set(S)
    ld = [sum(1 for i in ln if i in Sset) for ln in L]
    return min(ld) >= 1 and max(ld) <= C, ld


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    noinf = "--noinf" in sys.argv
    out = None
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
        args.remove(out)
    q, name, C = int(args[0]), args[1], int(args[2])
    seed = int(args[3]) if len(args) > 3 else 0
    F = field(q)
    t0 = time.time()
    f = None if name == "none" else make_f(F, name, seed)
    L = plane(F)
    rec = {"q": q, "f": name, "C": C, "seed": seed, "inf": not noinf}
    if f is not None:
        ga = graph_loads(F, f, L)
        rec["cap_f"] = max(ga)
        rec["missing_lines"] = sum(1 for v in ga if v == 0)
    cls, var, a_list, why = build_cnf(F, f, C, use_inf=not noinf)
    rec["t_build"] = round(time.time() - t0, 2)
    if cls is None:
        rec["res"] = "TRIVIAL_UNSAT:" + why
        print(json.dumps(rec), flush=True)
        return
    from pysat.solvers import Solver
    s = Solver(name="cadical195", bootstrap_with=cls)
    t1 = time.time()
    res = s.solve()
    rec["t_solve"] = round(time.time() - t1, 2)
    if res:
        model = s.get_model()
        inv = {v: i for i, v in var.items()}
        S = sorted(inv[v] for v in model if v > 0 and v in inv)
        if f is not None:
            S = sorted(set(S) | set(x * q + f[x] for x in range(q)))
        ok, ld = verify(F, S, C)
        assert ok
        rec["res"] = "SAT"
        rec["size"] = len(S)
        hist = {}
        for v in ld:
            hist[v] = hist.get(v, 0) + 1
        rec["hist"] = dict(sorted(hist.items()))
        rec["S"] = S
        if f is not None:
            g = {}
            for i in S:
                if i < q * q and i not in set(x * q + f[x] for x in range(q)):
                    g[i // q] = i % q
            rec["g"] = {str(k): v for k, v in sorted(g.items())}
            rec["I"] = [i - q * q for i in S if i >= q * q]
            rec["f_vals"] = f
    else:
        rec["res"] = "UNSAT"
    if out:
        with open(out, "a") as fh:
            fh.write(json.dumps(rec) + "\n")
    rec.pop("S", None)
    rec.pop("f_vals", None)
    print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
