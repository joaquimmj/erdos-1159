"""Independent cross-check (CP-SAT, one variable per point, symmetry as equalities, no orbit compression, no
redundant constraints): triangle-BBB configuration in PG(2,3^h) invariant under a group.
Field and plane: the wave-47 implementation (plane.py, read-only import from 2026-12-13_wave47_c3_deepen/scripts,
different modulus x^3 = x + 1 vs ... see that file), so coordinates are NOT shared with gen_tbbb.py.
Usage: python3 cpsat_tbbb.py h GROUP timelimit   GROUP in {rho, phi, rho,phi, rhophi}
"""
import sys, os, time, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..',
                                '2026-12-13_wave47_c3_deepen', 'scripts'))
import plane
from ortools.sat.python import cp_model


def main():
    h, gs, tl = int(sys.argv[1]), sys.argv[2], float(sys.argv[3])
    q = 3 ** h
    P = plane.PG2(plane.field(q))
    F = P.F
    C = {P.P((1, 0, 0)), P.P((0, 1, 0)), P.P((0, 0, 1))}
    m = cp_model.CpModel()
    X = [m.NewBoolVar('') for _ in range(P.N)]
    for c in C:
        m.Add(X[c] == 0)
    for L in P.lines:
        k = len(C & set(L))
        ld = sum(X[i] for i in L)
        if k == 2:
            m.Add(ld == 3)
        elif k == 1:
            m.Add(ld == 2)
        else:
            b = m.NewBoolVar('')
            m.Add(ld == 1 + 3 * b)
    fr = F.frob
    for i, (x, y, z) in enumerate(P.pts):
        for g in gs.split(','):
            if g == 'rho':
                j = P.P((y, z, x))
            elif g == 'phi':
                j = P.P((fr[x], fr[y], fr[z]))
            elif g == 'rhophi':
                j = P.P((fr[y], fr[z], fr[x]))
            m.Add(X[i] == X[j])
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_workers = 1
    t0 = time.time()
    r = sv.Solve(m)
    out = {'h': h, 'group': gs, 'status': sv.StatusName(r), 'time': round(time.time() - t0, 1)}
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = [i for i in range(P.N) if sv.Value(X[i])]
        out['size'] = len(S)
        out['spectrum'] = sorted(set(P.loads(S)))
    print(json.dumps(out))


if __name__ == '__main__':
    main()
