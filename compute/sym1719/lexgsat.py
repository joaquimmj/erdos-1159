#!/usr/bin/env python3
"""gsat.solve on one prime-order class of PGL(3,q) (index into cyc.classes(q)), optionally with lex-leader clauses.
usage: lexgsat.py q class_index lexk solve_timeout drat_timeout outdir   (lexk=0: plain gsat CNF)
Lex-leader soundness: N = N_PGL(<g>) maps <g>-invariant cap-4 blocking sets to such sets, so the induced
permutations of the orbit variables form a group H of symmetries of the projected solution set; the lex-least
vector of any H-orbit of solutions satisfies x <=_lex x∘σ for every σ in H, hence for any sample of H.
The counter auxiliaries are functions of nothing outside the clauses (one-directional), so any orbit assignment
satisfying the cardinality bounds extends to them; the lex clauses use fresh auxiliaries above gsat's.
Run from the repo root."""
import sys, os, json, random
R = os.getcwd()
sys.path.insert(0, f'{R}/results/symmetric_q17_19_23'); sys.path.insert(0, f'{R}/results/q13_symmetric')
import gsat, cyc
from orbsat import normalizer, lex_clauses

q, ci, lexk, T, DT, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
d, typ, A = cyc.classes(q)[ci]
info = dict(class_index=ci, d=d, type=typ, lex=lexk)
orig = gsat.build_cnf
def build_lex(q_, C, gens):
    B = orig(q_, C, gens)
    pts, idx, _ = gsat.plane(q_); plab, npo = B['plab'], B['npo']
    rep = {}
    for P, o in enumerate(plab): rep.setdefault(o, P)
    N = normalizer(A, q_, d); info['normalizer_order'] = len(N)
    sample = N if len(N) <= lexk else random.Random(1159).sample(N, lexk)
    perms = []
    for X in sample:
        pp = gsat.ptperm([X[0:3], X[3:6], X[6:9]], q_)
        sg = [plab[pp[rep[o]]] for o in range(npo)]
        assert all(plab[pp[P]] == sg[plab[P]] for P in range(len(pts))), 'not a normalizer element'
        perms.append(sg)
    lc, top = lex_clauses(perms, npo)
    sh = B['nv'] - npo   # move lex auxiliaries (> npo) above gsat's variables
    B['cnf'] = B['cnf'] + [[l if abs(l) <= npo else (l + sh if l > 0 else l - sh) for l in c] for c in lc]
    B['nv'] = top + sh
    return B
if lexk: gsat.build_cnf = build_lex
r = gsat.solve(q, 4, [A], T, tag=f'q{q}_c{ci:03d}_r{d}_lex{lexk}', outdir=out, drat_timeout=DT)
r.update(info)
print(json.dumps(r), flush=True)
