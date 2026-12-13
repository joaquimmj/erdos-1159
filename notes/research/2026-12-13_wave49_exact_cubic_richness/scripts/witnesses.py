"""Registry of stored witnesses used here (path relative to the repo root, p, cap C, source)."""
import os
from pgcore import REPO
SW = 'notes/research/2026-12-11_sweep_p41_151/witnesses'
KC = 'notes/research/2026-12-12_wave24_kcensus/witnesses'
B22 = 'notes/research/2026-12-11_wave22_B_local_invariant_search/witnesses'
G36 = 'notes/research/2026-12-13_wave49_p103_partial_hesse/out/witnesses'
LE = 'notes/research/2026-12-13_wave47_loweredge_decay/data'
W16 = 'notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit'

MAIN = [(p, '%s/p%d_K7.txt' % (SW, p), 7, 'sweep') for p in (59, 71, 73, 83, 89, 97, 101, 103, 107, 109, 113, 137, 139)]
MAIN += [(127, B22 + '/p127_K7_torus_3.txt', 7, 'w22'), (131, B22 + '/p131_K7_torus_5.txt', 7, 'w22')]
MAIN += [(p, '%s/p%d_K8_kr_3.txt' % (KC, p), 8, 'kr3') for p in (151, 157, 167, 179, 181, 193)]
MAIN += [(97, G36 + '/p97_K7_G36.txt', 7, 'G36'), (103, G36 + '/p103_K7_G36.txt', 7, 'G36'),
         (127, G36 + '/p127_K8_G36.txt', 8, 'G36'), (139, G36 + '/p139_K8_G36.txt', 8, 'G36'),
         (71, LE + '/wit_p71_C7_icosa_s147.txt', 7, 'w47')]
UNSTR = [(151, 'notes/research/2026-12-12_wave30_incidence/out/anneal_p151_C9.txt', 9, 'anneal')]
W16S = [(29, W16 + '/PG2_29_cap5_s78_1.txt', 5, 'W16'), (31, W16 + '/PG2_31_cap5_s75_1.txt', 5, 'W16'),
        (31, W16 + '/PG2_31_cap5_s77_1.txt', 5, 'W16'), (37, W16 + '/PG2_37_cap5_s77_1.txt', 5, 'W16'),
        (37, W16 + '/PG2_37_cap5_s93_1.txt', 5, 'W16'), (43, W16 + '/PG2_43_cap5_s101_1.txt', 5, 'W16'),
        (41, SW + '/p41_K5.txt', 5, 'sweep')]


def path(rel):
    return os.path.join(REPO, rel)
