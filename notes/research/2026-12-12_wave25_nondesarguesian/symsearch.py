#!/usr/bin/env python3
"""Group-invariant search for sets with all line loads in [1, C] in a translation plane (or its dual).

Collineations used (all checked to preserve the spread before use):
  translations u -> u + v;  semilinear maps (x, y) -> (a x^s, b y^s), s a power of Frobenius, a, b != 0;
  shears (x, y) -> (x, y + s_b(x)) where component b is {(x, s_b(x))}.
A random subgroup H = <g1, g2> (closure, order <= MAXORD) is chosen; S must be a union of H-orbits on
points; one constraint per H-orbit of lines; CP-SAT (one worker) decides each instance with a time limit.
With WS_STEPS=n in the environment, the weighted local search wsearch.c (binary path in WSEARCH) runs
first for n steps; CP-SAT is then skipped if SECONDS_PER_INSTANCE <= 0.  NO_SHEAR=1 drops the shears
from the pool; MINORD=m skips groups of order < m.
This is a heuristic search for upper bounds only: an INFEASIBLE instance excludes nothing outside H.

usage: python3 symsearch.py NAME C SECONDS_PER_INSTANCE TOTAL_SECONDS SEED [MAXORD] [P_POOL] > out
Prints "FOUND name C |S| group-description" and the point list when successful.
"""
import os, random, sys, time
import numpy as np
from ortools.sat.python import cp_model
import planes


def spread_perm_tools(F, comps):
    Q = F.q
    V = Q * Q
    key = {frozenset(U): i for i, U in enumerate(comps)}
    add = F.add
    def perm_from_map(fvec, fixes_ideal=False):
        img = np.array([fvec(v) for v in range(V)], dtype=np.int64)
        if len(set(img.tolist())) != V:
            return None
        if fixes_ideal:  # translations fix every ideal point
            return np.concatenate([img, np.arange(V, V + Q + 1, dtype=np.int64)])
        ideal = []
        for U in comps:
            k = key.get(frozenset(int(img[u]) for u in U))
            if k is None:
                return None
            ideal.append(V + k)
        return np.concatenate([img, np.array(ideal, dtype=np.int64)])
    def translation(w):
        wx, wy = w // Q, w % Q
        return perm_from_map(lambda v: int(add[v // Q, wx]) * Q + int(add[v % Q, wy]), True)
    def semilinear(a, b, e):
        return perm_from_map(lambda v: int(F.mul[a, F.pw(v // Q, F.p ** e)]) * Q + int(F.mul[b, F.pw(v % Q, F.p ** e)]))
    shear_tab = {}
    for b in range(Q):
        ys = {u // Q: u % Q for u in comps[b]}
        if len(ys) == Q:
            shear_tab[b] = ys
    def shear(b):  # (x, y) -> (x, y + s_b(x)), s_b read off component b; kept only if it preserves the spread
        if b not in shear_tab:
            return None
        sb = shear_tab[b]
        return perm_from_map(lambda v: (v // Q) * Q + int(add[v % Q, sb[v // Q]]))
    return translation, semilinear, shear


def closure(gens, maxord):
    N = len(gens[0])
    ident = np.arange(N)
    elems = {ident.tobytes(): ident}
    frontier = [ident]
    while frontier:
        nxt = []
        for g in frontier:
            for h in gens:
                c = h[g]
                k = c.tobytes()
                if k not in elems:
                    elems[k] = c
                    nxt.append(c)
                    if len(elems) > maxord:
                        return None
        frontier = nxt
    return list(elems.values())


def orbits(group, n):
    seen = -np.ones(n, dtype=np.int64)
    orbs = []
    for p in range(n):
        if seen[p] < 0:
            o = sorted({int(g[p]) for g in group})
            for x in o:
                seen[x] = len(orbs)
            orbs.append(o)
    return orbs, seen


def solve(lines, group, C, tlimit):
    N = len(lines)
    porbs, pid = orbits(group, N)
    lkey = {L: i for i, L in enumerate(lines)}
    # line orbits: image of line L under g is the line through g(L)
    done = np.zeros(N, dtype=bool)
    reps = []
    for i, L in enumerate(lines):
        if done[i]:
            continue
        reps.append(L)
        for g in group:
            done[lkey[tuple(sorted(int(g[p]) for p in L))]] = True
    rows = []
    for L in reps:
        cnt = {}
        for p in L:
            cnt[pid[p]] = cnt.get(pid[p], 0) + 1
        rows.append(cnt)
    ws = int(os.environ.get("WS_STEPS", "0"))
    if ws > 0:  # weighted local search on the orbit problem first (wsearch.c)
        import subprocess, tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".ws", delete=False) as fh:
            fh.write("%d %d %d\n" % (len(porbs), len(rows), C))
            for cnt in rows:
                fh.write("%d %s\n" % (len(cnt), " ".join("%d %d" % kv for kv in cnt.items())))
        out = subprocess.run([os.environ.get("WSEARCH", "./wsearch"), fh.name, "1", str(ws)],
                             capture_output=True, text=True).stdout.split("\n")
        os.unlink(fh.name)
        if out[0] == "FOUND":
            ks = set(map(int, out[1].split()))
            S = sorted(p for k, o in enumerate(porbs) if k in ks for p in o)
            return "LS_FOUND", S, len(porbs), len(reps)
        if tlimit <= 0:
            return "LS_" + out[0].replace(" ", ":"), None, len(porbs), len(reps)
    m = cp_model.CpModel()
    y = [m.NewBoolVar("o%d" % k) for k in range(len(porbs))]
    for L in reps:
        cnt = {}
        for p in L:
            cnt[pid[p]] = cnt.get(pid[p], 0) + 1
        expr = sum(c * y[k] for k, c in cnt.items())
        m.Add(expr >= 1)
        m.Add(expr <= C)
    s = cp_model.CpSolver()
    s.parameters.num_workers = 1
    s.parameters.max_time_in_seconds = tlimit
    s.parameters.random_seed = 1
    r = s.Solve(m)
    st = s.StatusName(r)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = sorted(p for k, o in enumerate(porbs) if s.Value(y[k]) for p in o)
        return st, S, len(porbs), len(reps)
    return st, None, len(porbs), len(reps)


def main():
    name, C, tl, total, seed = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
    maxord = int(sys.argv[6]) if len(sys.argv) > 6 else 64
    global PSL
    PSL = float(sys.argv[7]) if len(sys.argv) > 7 else 0.6   # probability a generator is from the pool
    rng = random.Random(seed)
    lines = planes.build(name)
    N = len(lines)
    dualmode = name.startswith("DHALL")
    F, comps = planes.spread_of("HALL" + name[5:] if dualmode else name)
    translation, semilinear, shear = spread_perm_tools(F, comps)
    Q = F.q
    if dualmode:
        base = planes.build("HALL" + name[5:])
        bkey = {L: i for i, L in enumerate(base)}
        def to_dual(g):  # permutation of Hall lines = permutation of points of the dual
            return np.array([bkey[tuple(sorted(int(g[p]) for p in L))] for L in base], dtype=np.int64)
    else:
        to_dual = lambda g: g
    # pool of spread-preserving semilinear maps (sampled)
    t0 = time.time()
    pool = []
    tries = 0
    for b in range(1, Q):
        g = shear(b) if os.environ.get("NO_SHEAR", "0") == "0" else None
        if g is not None and len(pool) < 20:
            pool.append(("sh(%d)" % b, g))
    while len(pool) < 40 and tries < 4000:
        tries += 1
        a, b, e = rng.randrange(1, Q), rng.randrange(1, Q), rng.randrange(F.h)
        if a == 1 and b == 1 and e == 0:
            continue
        g = semilinear(a, b, e)
        if g is not None:
            pool.append(("sl(%d,%d,%d)" % (a, b, e), g))
    print("# %s: %d shears/semilinear collineations found in %d tries (%.0fs)" % (name, len(pool), tries, time.time() - t0), flush=True)
    seen = set()
    while time.time() - t0 < total:
        k = rng.choice([1, 1, 1, 2])
        gens, desc = [], []
        for _ in range(k):
            if pool and rng.random() < PSL:
                d, g = rng.choice(pool)
            else:
                w = rng.randrange(1, Q * Q)
                d, g = "tr(%d)" % w, translation(w)
            gens.append(g); desc.append(d)
        G = closure(gens, maxord)
        if G is None or len(G) < max(2, int(os.environ.get("MINORD", "2"))):
            continue
        G = [to_dual(g) for g in G] if dualmode else G
        sig = tuple(sorted(len(o) for o in orbits(G, N)[0]))
        if (sig, tuple(desc)) in seen:
            continue
        seen.add((sig, tuple(desc)))
        st, S, no, nl = solve(lines, G, C, tl)
        print("# |H|=%d orbits=%d lineorbits=%d %s -> %s" % (len(G), no, nl, "*".join(desc), st), flush=True)
        if S:
            print("FOUND %s C=%d |S|=%d H=<%s> |H|=%d" % (name, C, len(S), ",".join(desc), len(G)))
            print(" ".join(map(str, S)))
            return 0
    print("NOTFOUND")
    return 1


if __name__ == "__main__":
    sys.exit(main())
