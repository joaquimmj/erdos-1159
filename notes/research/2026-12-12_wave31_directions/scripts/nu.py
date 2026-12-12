r"""nu_eps(S; P, l): the largest number of directions m on l\{P} such that some
U subset of S\l with |U| >= q - eps has at most one point on every line through P
and on every line through each chosen m (eps = 0: U is exactly a transversal of
the pencil at P, i.e. the graph of a function, and the chosen m are undetermined
directions of that function).

Rédei / Lovász–Schrijver (q = p prime): a non-linear graph has at most (p-3)/2
undetermined finite directions on l\{P}; Szőnyi's extension theorem covers small eps.
Usage: python3 nu.py q file eps npairs seed timelimit
"""
import random, sys
from ortools.sat.python import cp_model
from plane import Plane


def nu(P, S, Pt, l, eps, tl=20.0):
    q = P.q
    Sset = set(S)
    onl = set(P.lines[l])
    A = [s for s in S if s not in onl]
    M = cp_model.CpModel()
    x = {s: M.NewBoolVar('x%d' % s) for s in A}
    for j in P.pt_lines[Pt]:
        if j == l:
            continue
        pts = [x[s] for s in P.lines[j] if s in x]
        if eps == 0:
            M.Add(sum(pts) == 1)
        else:
            M.Add(sum(pts) <= 1)
    M.Add(sum(x.values()) >= q - eps)
    dirs = [m for m in P.lines[l] if m != Pt]
    z = {}
    for m in dirs:
        z[m] = M.NewBoolVar('z%d' % m)
        for j in P.pt_lines[m]:
            if j == l:
                continue
            pts = [x[s] for s in P.lines[j] if s in x]
            if not pts:
                if eps == 0:
                    M.Add(z[m] == 0)
                continue
            M.Add(sum(pts) <= 1).OnlyEnforceIf(z[m])
            if eps == 0:
                M.Add(sum(pts) >= 1).OnlyEnforceIf(z[m])
    M.Maximize(sum(z.values()))
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = tl
    sol.parameters.num_workers = 1
    st = sol.Solve(M)
    if st == cp_model.INFEASIBLE:
        return -1, 'INFEASIBLE'
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None, 'UNKNOWN'
    return int(sol.ObjectiveValue()), ('OPT' if st == cp_model.OPTIMAL else
                                       'FEAS(ub=%d)' % int(sol.BestObjectiveBound()))


def load_set(P, path):
    txt = open(path).read()
    if any(c == '#' for c in txt) or '\n' in txt.strip() and len(txt.split('\n')[0].split()) == 3:
        from plane import read_witness
        return read_witness(path, P)
    return [int(v) for v in txt.split()]


if __name__ == '__main__':
    q, path, eps, npairs, seed, tl = (int(sys.argv[1]), sys.argv[2], int(sys.argv[3]),
                                      int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6]))
    P = Plane(q)
    S = load_set(P, path)
    rnd = random.Random(seed)
    ext = [i for i in range(P.N) if i not in set(S)]
    if npairs == 0:   # all flags (P, l) with P external
        pairs = [(Pt, l) for Pt in ext for l in P.pt_lines[Pt]]
    else:
        pairs = []
        for _ in range(npairs):
            Pt = rnd.choice(ext)
            pairs.append((Pt, rnd.choice(P.pt_lines[Pt])))
    from collections import Counter
    hist, unk = Counter(), 0
    for Pt, l in pairs:
        v, st = nu(P, S, Pt, l, eps, tl)
        if st.startswith('FEAS') or v is None:
            unk += 1
        hist[v] += 1
    # contradiction with Lovasz-Schrijver needs (q-1)/2 finite undetermined directions
    print(q, path.split('/')[-1], '|S|=%d' % len(S), 'eps=%d' % eps,
          'flags=%d' % len(pairs), 'needed=%d' % ((q - 1) // 2),
          'hist=%s' % dict(sorted(hist.items(), key=lambda t: (t[0] is None, t[0]))),
          'nonoptimal=%d' % unk)
