# Polychromatic / cover-decomposition quantities of the line hypergraph of PG(2,q).
#
#   c(q)        least C with a blocking set meeting every line in 1..C points
#   pc(q)       polychromatic number: max k such that the points can be k-coloured
#               (points may stay uncoloured) with every line seeing every colour
#               = max number of pairwise disjoint blocking sets
#   pc_C(q)     max number of pairwise disjoint cap-C blocking sets
#   cpart(q)    least C such that ALL points can be partitioned into blocking sets
#               each meeting every line in at most C points
#
# usage: nice -n 19 python3 poly.py q [time_limit_per_call]
import sys, json, math
from pg import PG
from ortools.sat.python import cp_model

q = int(sys.argv[1]); TL = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0
G = PG(q); N = G.N; L = G.Lpts
# optional targeted call: poly.py q TL k C partition(0/1)   (C=0 means no cap)


def solve(k, C, partition):
    """k colour classes, each a blocking set with cap C (C=None: no cap)."""
    m = cp_model.CpModel()
    x = [[m.NewBoolVar('') for j in range(k)] for P in range(N)]
    for P in range(N):
        if partition:
            m.AddExactlyOne(x[P])
        else:
            m.AddAtMostOne(x[P])
    for l in L:
        for j in range(k):
            e = sum(x[P][j] for P in l)
            m.Add(e >= 1)
            if C is not None:
                m.Add(e <= C)
    # symmetry breaking: colour classes ordered by their smallest point (weak form)
    m.Add(x[0][0] == 1) if partition else None
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = TL; s.parameters.num_workers = 1
    r = s.Solve(m)
    st = s.StatusName(r)
    cls = None
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        cls = [[P for P in range(N) if s.Value(x[P][j])] for j in range(k)]
        # independent check
        for c in cls:
            ld = G.I[:, c].sum(1)
            assert ld.min() >= 1 and (C is None or ld.max() <= C)
    return st, cls


if len(sys.argv) > 3:
    k, C, part = int(sys.argv[3]), int(sys.argv[4]), bool(int(sys.argv[5]))
    st, cls = solve(k, C if C else None, part)
    print('target q=%d k=%d C=%s partition=%s:' % (q, k, C or None, part), st, sorted(len(c) for c in cls) if cls else '')
    if cls: json.dump(cls, open('target_q%d_k%d_C%d_p%d.json' % (q, k, C, part), 'w'))
    sys.exit(0)

out = {'q': q, 'N': N}
# c(q)
for C in range(1, q + 2):
    st, cls = solve(1, C, False)
    if st in ('OPTIMAL', 'FEASIBLE'):
        out['c'] = C; out['c_size'] = len(cls[0]); break
    out.setdefault('c_log', []).append((C, st))
c = out['c']
print('c', c, flush=True)

# pc(q): increase k until failure
k = 1; log = []
while True:
    st, cls = solve(k + 1, None, False)
    log.append((k + 1, st))
    if st in ('OPTIMAL', 'FEASIBLE'):
        k += 1; best = [len(cc) for cc in cls]
    else:
        break
out['pc'] = k; out['pc_log'] = log
print('pc', k, log, flush=True)

# pc_C(q) for C = c, c+1
for C in (c, c + 1):
    k = 1; log = []
    while True:
        st, cls = solve(k + 1, C, False)
        log.append((k + 1, st))
        if st in ('OPTIMAL', 'FEASIBLE'):
            k += 1
        else:
            break
    out['pc_cap%d' % C] = k; out['pc_cap%d_log' % C] = log
    print('pc_cap', C, k, log, flush=True)

# cpart(q): least C such that a partition into cap-C blocking sets exists (any k)
res = []
for C in range(c, q + 2):
    found = False
    kmin = math.ceil((q + 1) / C); kmax = out['pc']
    for kk in range(kmin, kmax + 1):
        st, cls = solve(kk, C, True)
        res.append((C, kk, st))
        if st in ('OPTIMAL', 'FEASIBLE'):
            found = True; out['cpart'] = C; out['cpart_k'] = kk
            out['cpart_sizes'] = sorted(len(cc) for cc in cls); break
    if found:
        break
out['cpart_log'] = res
print('cpart', out.get('cpart'), res, flush=True)
json.dump(out, open('poly_q%d.json' % q, 'w'))
