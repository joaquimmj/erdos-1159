"""Controls: for every stored (1..4)-set (q = 9: 24 wave-19 sets; q = 27: the 54-set; p = 7, 11 repo sets)
compute the derived dual set U, its fold, line-freeness (branch), excess and richness of the dual lines P*."""
from common import PG, load_controls, analyse, U_range
Gs = {}
seen = set()
for q, lab, S in load_controls():
    if q not in Gs: Gs[q] = PG(q)
    G = Gs[q]
    d = analyse(G, S)
    key = (q, d['s'], d['types'], d['minimal'], d['linefree'], d['rich_min'])
    rng = U_range(q, d['s'])
    print(lab, d, 'moment |U| range/E range:', rng, 'dup' if key in seen else '')
    seen.add(key)
