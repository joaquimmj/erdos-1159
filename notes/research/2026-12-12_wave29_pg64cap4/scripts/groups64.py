"""Cap-4 blocking sets of PG(2,64) invariant under named subgroups of PGammaL(3,64)
outside the Singer normaliser: conic (hyperoval) stabiliser, diagonal torus, Baer PG(2,8)
stabiliser, Hermitian-unital stabiliser.  Orbit model + moment identities, CP-SAT 1 worker.
usage: groups64.py TL MAXORB OUT.jsonl [FAMILY ...]"""
import json, pickle, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coords64 as C
from ortools.sat.python import cp_model

HERE = os.path.dirname(os.path.abspath(__file__))
ON = pickle.load(open(os.path.join(HERE, "..", "data", "inc64.pkl"), "rb"))
N = C.N
z = C.EXP  # z[i] = zeta^i
I3 = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def M(rows):
    return tuple(tuple(r) for r in rows)


def sym2(a, b, c, d):
    # (s,t) -> (as+bt, cs+dt) on the conic (s^2, st, t^2), char 2
    return M([[C.mul(a, a), 0, C.mul(b, b)],
              [C.mul(a, c), C.mul(a, d) ^ C.mul(b, c), C.mul(b, d)],
              [C.mul(c, c), 0, C.mul(d, d)]])


def diag(a, b, c):
    return M([[a, 0, 0], [0, b, 0], [0, 0, c]])


def matmul(A, B):
    return M([[C.mul(A[i][0], B[0][j]) ^ C.mul(A[i][1], B[1][j]) ^ C.mul(A[i][2], B[2][j])
               for j in range(3)] for i in range(3)])


def proj_order(A, maxo=5000):
    X = A
    for k in range(1, maxo):
        # scalar?
        s = X[0][0]
        if s and all((X[i][j] == (s if i == j else 0)) for i in range(3) for j in range(3)):
            return k
        X = matmul(X, A)
    return None


def find_order65():
    rnd = random.Random(1)
    while True:
        a, b, c, d = (rnd.randrange(64) for _ in range(4))
        if C.mul(a, d) ^ C.mul(b, c) == 0:
            continue
        A = sym2(a, b, c, d)
        if proj_order(A, 200) == 65:
            return A


def power(A, k):
    R = I3
    for _ in range(k):
        R = matmul(R, A)
    return R


CONIC = set(C.PIDX[C.norm((C.mul(s, s), C.mul(s, t), C.mul(t, t)))] for s in range(64) for t in range(64) if s or t)
assert len(CONIC) == 65
NUCLEUS = C.PIDX[(0, 1, 0)]
HYPEROVAL = CONIC | {NUCLEUS}


def herm(P):  # x z^8 + x^8 z + y^9 (antidiagonal Hermitian form)
    x, y, w = P
    return C.mul(x, C.pw(w, 8)) ^ C.mul(C.pw(x, 8), w) ^ C.pw(y, 9)


UNITAL = set(i for i, P in enumerate(C.PTS) if herm(P) == 0)
assert len(UNITAL) == 513, len(UNITAL)
BAER = set(i for i, P in enumerate(C.PTS) if all(C.pw(c, 8) == c for c in P))
assert len(BAER) == 73


def unitary_unipotents():
    out = []
    for al in (1, z[1], z[5]):
        for be in range(64):
            A = M([[1, al, be], [0, 1, C.pw(al, 8)], [0, 0, 1]])
            g = (A, 0)
            if set(C.perm(g)[i] for i in UNITAL) == UNITAL:
                out.append(A); break
    return out


def check_preserves(g, S):
    p = C.perm(g)
    return set(p[i] for i in S) == set(S)


FROB = {e: (I3, e) for e in (1, 2, 3)}


def catalogue(fams):
    G = []
    zeta = z[1]
    if "conic" in fams:
        g63 = sym2(zeta, 0, 0, 1)
        A65 = find_order65()
        for k, o in ((1, 63), (3, 21), (7, 9), (9, 7)):
            base = [(power(g63, k), 0)]
            G.append(("conic:C%d" % o, base))
            for e in (1, 2, 3):
                G.append(("conic:C%d+frob%d" % (o, e), base + [FROB[e]]))
        for k, o in ((1, 65), (5, 13), (13, 5)):
            base = [(power(A65, k), 0)]
            G.append(("conic:C%d" % o, base))
            G.append(("conic:C%d+inv" % o, base + [(sym2(0, 1, 1, 0), 0)]))
        # elementary abelian translations t -> t + b, b in additive subgroup
        for name, bs in (("E4", [1, z[21]]), ("E8", [1, z[9], z[18]]), ("E2a", [1]),
                         ("E16", [1, z[1], z[2], z[3]]), ("E32", [1, z[1], z[2], z[3], z[4]])):
            base = [(sym2(1, b, 0, 1), 0) for b in bs]
            G.append(("conic:%s" % name, base))
            G.append(("conic:%s+C7" % name, base + [(sym2(z[9], 0, 0, 1), 0)]))
            G.append(("conic:%s+C3" % name, base + [(sym2(z[21], 0, 0, 1), 0)]))
        G.append(("conic:PGL(2,8)", [(sym2(1, 1, 0, 1), 0), (sym2(z[9], 0, 0, 1), 0), (sym2(0, 1, 1, 0), 0)]))
        G.append(("conic:PGL(2,4)", [(sym2(1, 1, 0, 1), 0), (sym2(z[21], 0, 0, 1), 0), (sym2(0, 1, 1, 0), 0)]))
        G.append(("conic:PGL(2,4)+frob1", [(sym2(1, 1, 0, 1), 0), (sym2(z[21], 0, 0, 1), 0), (sym2(0, 1, 1, 0), 0), FROB[1]]))
        G.append(("conic:PGL(2,2)+frob1", [(sym2(1, 1, 0, 1), 0), (sym2(0, 1, 1, 0), 0), FROB[1]]))
        G.append(("conic:D126", [(g63, 0), (sym2(0, 1, 1, 0), 0)]))
        G.append(("conic:D42", [(power(g63, 3), 0), (sym2(0, 1, 1, 0), 0)]))
        G.append(("conic:D18", [(power(g63, 7), 0), (sym2(0, 1, 1, 0), 0)]))
        G.append(("conic:D14+frob3", [(power(g63, 9), 0), (sym2(0, 1, 1, 0), 0), FROB[3]]))
    if "torus" in fams:
        seen = set()
        for o, step in ((63, 1), (21, 3)):
            for k in range(63):
                key = (o, k)
                g = diag(z[step], z[(step * k) % 63], 1)
                G.append(("torus:diag(z^%d,z^%d,1)" % (step, (step * k) % 63), [(g, 0)]))
        for k in range(0, 63, 1):
            g = diag(z[1], z[k], 1)
            G.append(("torus:diag(z,z^%d,1)+frob1" % k, [(g, 0), FROB[1]]))
    if "baer" in fams:
        w = z[9]  # generator of GF(8)*
        Pm = M([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
        Tm = M([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
        G.append(("baer:T49", [(diag(w, 1, 1), 0), (diag(1, w, 1), 0)]))
        G.append(("baer:T49.C3", [(diag(w, 1, 1), 0), (diag(1, w, 1), 0), (Pm, 0)]))
        G.append(("baer:T49.S3", [(diag(w, 1, 1), 0), (diag(1, w, 1), 0), (Pm, 0), (Tm, 0)]))
        G.append(("baer:T49.S3+frob3", [(diag(w, 1, 1), 0), (diag(1, w, 1), 0), (Pm, 0), (Tm, 0), FROB[3]]))
        G.append(("baer:T49.C3+frob1", [(diag(w, 1, 1), 0), (diag(1, w, 1), 0), (Pm, 0), FROB[1]]))
        G.append(("baer:C7diag.C3", [(diag(w, C.pw(w, 2), C.pw(w, 4)), 0), (Pm, 0)]))
        G.append(("baer:C7xC7+frob1", [(diag(w, 1, 1), 0), (diag(1, w, 1), 0), FROB[1]]))
        # unipotent of PGL(3,8): elations with entries in GF(8)
        G.append(("baer:U(3,8)-sylow", [(M([[1, a, 0], [0, 1, 0], [0, 0, 1]]), 0) for a in (1, w, C.pw(w, 2))] +
                  [(M([[1, 0, 0], [0, 1, a], [0, 0, 1]]), 0) for a in (1, w, C.pw(w, 2))]))
        G.append(("baer:elations-axis-GF8", [(M([[1, 0, a], [0, 1, 0], [0, 0, 1]]), 0) for a in (1, w, C.pw(w, 2))] +
                  [(M([[1, 0, 0], [0, 1, a], [0, 0, 1]]), 0) for a in (1, w, C.pw(w, 2))]))
    if "unitary" in fams:
        U = unitary_unipotents()
        a = z[1]
        tor = diag(a, 1, C.inv(C.pw(a, 8)))
        nine = diag(1, z[7], 1)
        assert check_preserves((tor, 0), UNITAL) and check_preserves((nine, 0), UNITAL)
        G.append(("unitary:C63", [(tor, 0)]))
        G.append(("unitary:C63+frob1", [(tor, 0), FROB[1]]))
        G.append(("unitary:C63xC9", [(tor, 0), (nine, 0)]))
        G.append(("unitary:C21xC9", [(power(tor, 3), 0), (nine, 0)]))
        G.append(("unitary:C7xC9", [(power(tor, 9), 0), (nine, 0)]))
        G.append(("unitary:C9xC9", [(power(tor, 7), 0), (nine, 0)]))
        G.append(("unitary:C63xC9+frob1", [(tor, 0), (nine, 0), FROB[1]]))
        G.append(("unitary:C21xC9+frob1", [(power(tor, 3), 0), (nine, 0), FROB[1]]))
        G.append(("unitary:C63+inv", [(tor, 0), (M([[0, 0, 1], [0, 1, 0], [1, 0, 0]]), 0)]))
        G.append(("unitary:C21xC9+inv", [(power(tor, 3), 0), (nine, 0), (M([[0, 0, 1], [0, 1, 0], [1, 0, 0]]), 0)]))
        if U:
            G.append(("unitary:unip%d" % len(U), [(A, 0) for A in U]))
            G.append(("unitary:unip+C7", [(A, 0) for A in U] + [(power(tor, 9), 0)]))
            G.append(("unitary:unip+C9", [(A, 0) for A in U] + [(nine, 0)]))
            G.append(("unitary:unip1+C9", [(U[0], 0), (nine, 0)]))
            G.append(("unitary:unip1+C21", [(U[0], 0), (power(tor, 3), 0)]))
            G.append(("unitary:unip1", [(U[0], 0)]))
    return G


def uf_orbits(perms):
    par = list(range(N))

    def f(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    for p in perms:
        for x in range(N):
            a, b = f(x), f(p[x])
            if a != b:
                par[a] = b
    lab = {}; orb = [0] * N
    for x in range(N):
        r = f(x)
        orb[x] = lab.setdefault(r, len(lab))
    return orb, len(lab)


def solve(porb, k, lorb, kl, tl):
    size = [0] * k
    for x in range(N):
        size[porb[x]] += 1
    lsize = [0] * kl
    rep = [None] * kl
    for L in range(N):
        lsize[lorb[L]] += 1
        if rep[lorb[L]] is None:
            rep[lorb[L]] = L
    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for _ in range(k)]
    sv = list(range(111, 151))
    zz = {s: m.NewBoolVar("") for s in sv}
    m.AddExactlyOne(zz.values())
    m.Add(sum(size[i] * x[i] for i in range(k)) == sum(s * zz[s] for s in sv))
    m1 = []; m2 = []
    for j in range(kl):
        row = {}
        for p in ON[rep[j]]:
            row[porb[p]] = row.get(porb[p], 0) + 1
        b = [m.NewBoolVar("") for _ in range(4)]
        m.AddExactlyOne(b)
        m.Add(sum(c * x[o] for o, c in row.items()) == sum((v + 1) * b[v] for v in range(4)))
        m1.append(sum(lsize[j] * (v + 1) * b[v] for v in range(4)))
        m2.append(sum(lsize[j] * (v + 1) * v * b[v] for v in range(4)))
    m.Add(sum(m1) == sum(65 * s * zz[s] for s in sv))
    m.Add(sum(m2) == sum(s * (s - 1) * zz[s] for s in sv))
    so = cp_model.CpSolver()
    so.parameters.num_workers = 1
    so.parameters.max_time_in_seconds = tl
    st = so.Solve(m)
    S = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        keep = {i for i in range(k) if so.Value(x[i])}
        S = [p for p in range(N) if porb[p] in keep]
    return so.StatusName(st), S, so.WallTime()


def main():
    TL = float(sys.argv[1]); MAXORB = int(sys.argv[2]); OUT = sys.argv[3]; fams = sys.argv[4:]
    G = catalogue(fams)
    seen = set()
    with open(OUT, "w") as fo:
        for name, gens in G:
            pp = [C.perm(g) for g in gens]
            lp = [C.line_perm(g, p, ON) for g, p in zip(gens, pp)]
            porb, k = uf_orbits(pp)
            lorb, kl = uf_orbits(lp)
            key = tuple(porb)
            rec = {"group": name, "point_orbits": k, "line_orbits": kl}
            if key in seen:
                rec["status"] = "DUPLICATE_PARTITION"
            elif k > MAXORB:
                rec["status"] = "SKIPPED_TOO_MANY_ORBITS"
            else:
                seen.add(key)
                st, S, wt = solve(porb, k, lorb, kl, TL)
                rec.update({"status": st, "time": round(wt, 2)})
                if S: rec["S"] = S
            fo.write(json.dumps(rec) + "\n"); fo.flush()
            print({a: b for a, b in rec.items() if a != "S"}, flush=True)


if __name__ == "__main__":
    main()
