"""nu_U on S_A(27) and, for comparison, on a prime set of similar order (q = 31 cap-6 witness), longer time limit."""
import os, json, plane, sets, nu_dual
R = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
P = plane.PG2(27)
r27 = nu_dual.run(27, sets.S_A(P), 2, seed=3, tlimit=90)
print(27, 'S_A', r27, flush=True)
f = 'notes/research/2026-12-12_wave30_incidence/out/anneal_p31_C6.txt'
P31 = plane.PG2(31); S31 = [P31.index(v) for v in plane.read_coords(os.path.join(R, f))]
r31 = nu_dual.run(31, S31, 2, seed=3, tlimit=90)
print(31, 'anneal_p31_C6 LSmax_nonlinear=14', r31, flush=True)
json.dump(dict(q27=r27, q31=r31), open('../data/nu_dual_27_31.json', 'w'))
