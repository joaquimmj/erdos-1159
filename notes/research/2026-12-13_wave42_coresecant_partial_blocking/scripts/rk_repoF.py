"""R_K (rk_abstract.solve) with F = a stored set: the repo 29-point (1..5)-set of PG(2,13) (results/q13_cap5.txt),
and the real q = 27 54-set / p = 11 21-set as positive controls. Usage: python3 rk_repoF.py secs"""
import sys, os
from kcommon import *
import rk_abstract as R
secs = float(sys.argv[1])
G = PG(13)
F = R.relaxF.read_set(G, os.path.join(RES, '..', '..', 'results', 'q13_cap5.txt'))
for fold in (False, True):
    for cpl in (False, True):
        st, out, mr = R.solve(G, F, secs, cpl, fold=fold)
        print(f"p=13 repo cap-5 s={len(F)} fold={fold} cpl={cpl} Krange=[{mr['Kmin']},{mr['Kmax']}] -> {st}"
              + (f" |K|={out[0]} |D|={out[1]} K by F-load={out[2]} D by F-load={out[3]}" if out else ''), flush=True)
for q, lab, S in c2common.load_controls():
    if lab not in ('w19_q27_0', 'results_q11'): continue
    G = PG(q)
    st, out, mr = R.solve(G, S, secs, False, fold=True)
    print(f"control {lab} q={q} s={len(S)} fold=True -> {st}" + (f" |K|={out[0]} |D|={out[1]}" if out else ''), flush=True)
