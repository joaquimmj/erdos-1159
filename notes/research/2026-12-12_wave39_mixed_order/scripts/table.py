"""Tabulate |U|, tangent counts, defects and dual-direction facts on repo witnesses, local-search sets
and the 3^r sets.  Output: ../data/table.json and a text table on stdout."""
import os, glob, json, plane, sets, metrics
R = os.path.normpath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))   # repo root
NR = os.path.join(R, 'notes', 'research')
coord_files = [
    (7, 'results/q7_cap4.txt'), (11, 'results/q11_cap4.txt'), (13, 'results/q13_cap5.txt'),
    (13, 'results/q13_cap5_illes_pisinger24.txt'),
    (17, 'results/q17_cap5.txt'), (19, 'results/q19_cap5.txt'),
    (31, 'notes/research/2026-12-12_wave30_incidence/out/anneal_p31_C6.txt'),
    (37, 'notes/research/2026-12-12_wave32_mobius_helfgott/data/cap5_PG2_37_coords.txt'),
    (41, 'notes/research/2026-12-11_sweep_p41_151/witnesses/p41_K5.txt'),
    (47, 'notes/research/2026-12-12_wave32_mobius_helfgott/data/PG2_47_cap6_129pts.txt'),
    (59, 'notes/research/2026-12-11_sweep_p41_151/witnesses/p59_K7.txt'),
    (71, 'notes/research/2026-12-11_sweep_p41_151/witnesses/p71_K7.txt'),
    (101, 'notes/research/2026-12-11_sweep_p41_151/witnesses/p101_K7.txt'),
]
rows = []
def add(I, S, name):
    r = metrics.analyse(I, S, name); rows.append(r); print(fmt(r), flush=True)
def fmt(r):
    t = ' '.join(f"{r['t'][i]}" for i in sorted(r['t']))
    s = (f"{r['name']:<34} q={r['q']:<3} C={r['C']} s={r['s']:<4} T={r['T']:<4} t=[{t}] |U|={r['U']} LP={r['U_lp']} "
         f"P41={r['prop41']} Ball={r['ball']} (t+1)q={r['tplus1_q']} tau={r['tau']} tau0={r['tau0']} eP={r['eP']} "
         f"nQ={r['nQ']} atmin={r['nQ_at_min']} eQ={r['eQ']} Z>=q={r['Z_ge_q']} alldet={r['dual_dirs_all_determined']}")
    if 'F' in r: s += f" F={r['F']} D={r['D']} I=({r['U_interval'][0]:.1f},{r['U_interval'][1]:.1f}) pin={r['pin_ok']}"
    return s
inc = {}
def I(q):
    if q not in inc: inc[q] = metrics.Incidence(q)
    return inc[q]
for q, f in coord_files:
    path = os.path.join(R, f)
    if not os.path.exists(path): print('missing', f); continue
    S = [I(q).index_of(v) for v in plane.read_coords(path)]
    add(I(q), S, os.path.basename(f))
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), '..', 'data', 'ls', '*.txt'))):
    q = int(os.path.basename(f).split('_')[0][1:])
    S = [I(q).index_of(v) for v in plane.read_coords(f)]
    add(I(q), S, 'ls_' + os.path.basename(f)[:-4])
for q in (9, 27, 81):
    P = I(q).P
    add(I(q), sets.S_A(P), f'S_A(q={q},Q=3)')
P9 = I(9).P
add(I(9), sets.baer(P9), 'Baer(9)'); add(I(9), sets.unital(P9), 'unital(9)')
json.dump(rows, open(os.path.join(os.path.dirname(__file__), '..', 'data', 'table.json'), 'w'), indent=1, default=str)
