"""CP-SAT search for Theorem-C3 configuration types with an imposed symmetry, plus exact type classifier.
tBBB with cyclic symmetry (x:y:z) -> (y:z:x) of the centre triangle X=(1,0,0), Y=(0,1,0), Z=(0,0,1).
Usage: python3 types27.py q timelimit"""
import sys, time, json
from ortools.sat.python import cp_model
import plane


def classify(P, S):
    """Return (centres with lambda, A/B status) if v = (1 - x_L) mod 3 is a combination of <= 3 pencils, by
    brute force on candidate centres (points with >= q-1 defect lines of one value)."""
    x = P.loads(S); q = P.F.q
    v = [(1 - t) % 3 for t in x]
    cand = []
    for i in range(P.N):
        vals = [v[j] for j in P.ptlines[i]]
        for lam in (1, 2):
            if vals.count(lam) >= q - 1: cand.append((i, lam))
    import itertools
    for c in range(0, 4):
        for comb in itertools.combinations(cand, c):
            if len({i for i, _ in comb}) < c: continue
            w = [0] * P.N
            for i, lam in comb:
                for j in P.ptlines[i]: w[j] = (w[j] + lam) % 3
            if w == v:
                Ss = set(S)
                return [(P.pts[i], lam, 'A' if i in Ss else 'B') for i, lam in comb]
    return None


def tBBB(q, tl, sym=True):
    P = plane.PG2(plane.field(q)); s = 2 * q + 4
    Xc, Yc, Zc = P.P((1, 0, 0)), P.P((0, 1, 0)), P.P((0, 0, 1)); C = {Xc, Yc, Zc}
    m = cp_model.CpModel(); X = [m.NewBoolVar('') for _ in range(P.N)]
    for c in C: m.Add(X[c] == 0)
    for j, L in enumerate(P.lines):
        k = len(C & set(L)); ld = sum(X[i] for i in L)
        if k == 2: m.Add(ld == 3)
        elif k == 1: m.Add(ld == 2)
        else:
            b = m.NewBoolVar(''); m.Add(ld == 1 + 3 * b)
    m.Add(sum(X) == s)
    if sym:
        for i, (x, y, z) in enumerate(P.pts):
            m.Add(X[i] == X[P.P((y, z, x))])
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_workers = 1
    t0 = time.time(); r = sv.Solve(m); st = sv.StatusName(r)
    out = {'q': q, 'type': 'tBBB', 'sym': 'cyclic' if sym else None, 's': s, 'status': st, 'time': round(time.time() - t0, 1)}
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = [i for i in range(P.N) if sv.Value(X[i])]
        out['points'] = [P.pts[i] for i in S]; out['loads'] = sorted(set(P.loads(S))); out['classify'] = classify(P, S)
    return out


if __name__ == '__main__':
    q = int(sys.argv[1]); tl = float(sys.argv[2])
    print(json.dumps(tBBB(q, tl)), flush=True)
