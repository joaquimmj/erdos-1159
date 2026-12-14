"""Heuristic H1: fine pencil-profile classes of outside points have typical size about
q^2 / (number of profiles) with #profiles ~ q^((C-2)/2) (C coordinates nu_1..nu_C,
two linear identities remove two, each free coordinate fluctuating on scale sqrt(q)).  Prints the
number of distinct profiles, the median and maximal class size, and q^(2-(C-1)/2)."""
import sys, os
import numpy as np
from plane import read_witness, two_graph
from classes import mkplane

W = sys.argv[1] if len(sys.argv) > 1 else '../..'
cases = [(23, '2026-12-10_wave9_construct_triangle/W9-construct/wit/p23_K5_draft.txt'),
         (29, '2026-12-10_wave9_construct_triangle/W9-construct/wit/p29_K5_draft.txt'),
         (41, '2026-12-11_sweep_p41_151/witnesses/p41_K5.txt'),
         (53, '2026-12-10_wave9_construct_triangle/W9-construct/wit/p53_K6_w2.txt'),
         (101, '2026-12-11_sweep_p41_151/witnesses/p101_K7.txt'),
         (139, '2026-12-11_sweep_p41_151/witnesses/p139_K7.txt'),
         (27, 'twograph'), (243, 'twograph')]
for q, src in cases:
    Pl = mkplane(q)
    S = two_graph(Pl) if src == 'twograph' else read_witness(os.path.join(W, src), Pl)
    ind = np.zeros(Pl.n, np.int64); ind[S] = 1
    x = Pl.loads(ind); C = int(x.max())
    XL = x[Pl.LP][ind == 0]
    prof = np.stack([(XL == j).sum(axis=1) for j in range(1, C + 1)], axis=1)
    _, cnt = np.unique(prof, axis=0, return_counts=True)
    print(f'q={q} C={C} s={len(S)} outside={int((ind==0).sum())} profiles={len(cnt)} '
          f'median class={int(np.median(cnt))} max class={cnt.max()} q^((C-2)/2)={q ** ((C - 2) / 2):.0f} q^(2-(C-2)/2)={q ** (2 - (C - 2) / 2):.1f}')
