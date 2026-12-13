"""nu_U (max undetermined dual directions of a NON-linear dual transversal of U) on random flags."""
import os, sys, json, plane, sets, metrics, nu_dual
R = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
def load(q, f):
    I = metrics.Incidence(q) if q in (9, 27) else None
    P = plane.PG2(q)
    return [P.index(v) for v in plane.read_coords(os.path.join(R, f))]
cases = []
cases.append((7, 'results/q7_cap4.txt', None)); cases.append((11, 'results/q11_cap4.txt', None))
cases.append((13, 'results/q13_cap5.txt', None)); cases.append((17, 'results/q17_cap5.txt', None))
cases.append((9, None, 'S_A')); cases.append((9, None, 'unital')); cases.append((9, None, 'baer'))
cases.append((27, None, 'S_A'))
nfl = int(sys.argv[1]) if len(sys.argv) > 1 else 6; tl = float(sys.argv[2]) if len(sys.argv) > 2 else 15
out = []
for q, f, kind in cases:
    P = plane.PG2(q)
    S = load(q, f) if f else getattr(sets, kind)(P)
    res = nu_dual.run(q, S, nfl, seed=1, tlimit=tl)
    name = f or kind
    print(q, name, 'needed(LS)=', (q - 1) // 2, 'LSmax_nonlinear=', (q - 3) // 2, res, flush=True)
    out.append(dict(q=q, set=name, flags=res))
json.dump(out, open(os.path.join(os.path.dirname(__file__), '..', 'data', 'nu_dual.json'), 'w'))
