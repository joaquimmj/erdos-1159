"""OPB encodings of R(q, centres, U2, d) for RoundingSat (native PB cardinality reasoning) with optional
  * redundant identities (per-point incidence identity in unary load bits, global pair identity);
  * a cube: prescribed pencil profile (x_c, a_1..a_4) at a second centre c (cube-and-conquer over profiles).
Base model = mc.build(unary=True) (wave 48).  Every extra row is valid for the relaxation (identities hold for
every 0/1 point vector), and the cubes partition the feasible set (every exact line through c has load 1..4)."""
import os
import sys
import json
import itertools
from math import comb
from mc import build, check
from plane import Plane
from tools import tool, run, sha, WORK


def model(q, centres, d, units_in=(), cube=None, redundant=True, P=None):
    M, P, X, exact, far = build(q, centres, "U2", d, None, units_in, (), P=P, unary=True)
    s = 2 * q + 2
    # unary bits for every exact line too (y_t = [n >= t], t = 1..4; n in 1..4)
    Y = {}
    for j in sorted(exact):
        ys = [M.new() for _ in range(4)]
        M.eq([(1, X[i]) for i in P.L[j]] + [(-1, v) for v in ys], 0, f"une:{j}")
        for t in range(3):
            M.ge([(1, ys[t]), (-1, ys[t + 1])], 0)
        M.ge([(1, ys[0])], 1)
        Y[j] = ys + [None]
    # far-line unary bits were created by build() right after X, in sorted(far) order: recover them
    # (build creates q+1 bits per far line in order of `far`)
    base = P.N
    for idx, j in enumerate(far):
        Y[j] = [base + idx * (q + 1) + t + 1 for t in range(q + 1)]
    if redundant:
        M.eq([(1, X[i]) for i in range(P.N)], s, "card")
        for i in range(P.N):
            terms = [(1, v) for j in P.through[i] for v in Y[j] if v is not None] + [(-q, X[i])]
            M.eq(terms, s, f"id:{i}")
        # sum_L C(n_L,2) = C(s,2):  C(n,2) = sum_{t>=2} (t-1) y_t
        terms = []
        for j in range(P.N):
            for t, v in enumerate(Y[j]):
                if v is not None and t >= 1:
                    terms.append((t, v))
        M.eq(terms, comb(s, 2), "pairs")
    if cube is not None:
        c, (sig, a) = cube
        M.ge([(1 if sig else -1, X[c])], 1 if sig else 0, "cube_sig")
        for k in range(1, 5):
            terms = []
            for j in P.through[c]:
                yk = Y[j][k - 1]
                yk1 = Y[j][k] if k < 4 else None
                terms.append((1, yk))
                if yk1 is not None:
                    terms.append((-1, yk1))
            M.eq(terms, a[k - 1], f"cube_a{k}")
    return M, P, X, exact, far


def check_far_index(q, centres, P):
    """sanity: the variable layout assumed in model() (X = 1..N, then q+1 bits per far line)."""
    M, P2, X, exact, far = build(q, centres, "U2", 2, None, (), (), P=P, unary=True)
    assert X == list(range(1, P.N + 1))
    assert M.nv == P.N + len(far) * (q + 1)


def profiles_at(q, c_on_O_line_load=2):
    """pencil profiles (sig, a) at a second centre c != O with O not in S: the line cO has load 2.
    sum_k a_k = q + 1, sum_k k a_k = s + q sig, a_2 >= 1."""
    s = 2 * q + 2
    out = []
    for sig in (0, 1):
        for a in itertools.product(range(q + 2), repeat=4):
            if sum(a) == q + 1 and sum((k + 1) * a[k] for k in range(4)) == s + q * sig and a[1] >= 1:
                out.append((sig, a))
    return out


def solve(q, centres, d, units_in=(), cube=None, redundant=True, timeout=600, name="x", proof=False, P=None):
    M, P, X, exact, far = model(q, centres, d, units_in, cube, redundant, P)
    fn = os.path.join(WORK, name + ".opb")
    M.write_opb(fn)
    cmd = [tool("roundingsat"), "--print-sol=1", fn]
    pf = os.path.join(WORK, name + ".pbp")
    if proof:
        cmd.insert(1, f"--proof-log={pf}")
    out, t = run(cmd, timeout)
    st = "TIMEOUT" if t >= timeout - 1 else "ERROR"
    for line in out.splitlines():
        if line.startswith("s "):
            st = line[2:].strip()
    r = {"q": q, "centres": centres, "d": d, "units": list(units_in), "cube": cube, "redundant": redundant,
         "vars": M.nv, "rows": len(M.rows), "opb": sha(fn), "status": st, "sec": round(t, 1)}
    if st.startswith("SAT"):
        vals = {}
        for line in out.splitlines():
            if line.startswith("v "):
                for tok in line[2:].split():
                    vals[int(tok.lstrip("-x"))] = 0 if tok.startswith("-") else 1
        x = [vals.get(X[i], 0) for i in range(P.N)]
        ok, info = check(P, x, centres, "U2", d, exact, far, None, units_in, ())
        r["model_ok"], r["info"], r["S"] = ok, info, [i for i in range(P.N) if x[i]]
    return r, fn
