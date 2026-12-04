"""Facts for q=13, (k,s,t4) = (7,24,40) read off the COMPLETE list of integer level-1 type vectors written by
compute/l2cat/l2bb.py and checked exhaustive by compute/l2cat/verify_l2bb.py (exact, Fraction).
usage: python3 facts724.py l2nl.json [l2.json]   (first file: lemma-free run; second: LEMMAS=1 run, optional)
Every fact is asserted over ALL listed x of the lemma-free file (also those killed at level 2), so it uses only
double counting (+ the verifier).  Integer checks only."""
import sys, json
d = json.load(open(sys.argv[1])); assert not d.get('lemmas') and (d['p'], d['k'], d['s']) == (13, 7, 24)
T = [(a, tuple(v)) for a, v in d['types']]; XS = [e['x'] for e in d['xs']]
assert tuple(d['t']) == (113, 27, 3, 40)
k, s, t4 = 7, 24, 40
Sty = lambda x: {T[q][1]: c for q, c in enumerate(x) if c and T[q][0] == 1}
Oty = lambda x: {T[q][1]: c for q, c in enumerate(x) if c and T[q][0] == 0}
for x in XS:
    S, O = Sty(x), Oty(x)
    assert sum(S.values()) == s and sum(c*v[3] for v, c in S.items()) == 4*t4          # (E1) sanity
    assert all(v[3] >= 5 for v in S)                                                  # F1: v4 >= 5 on S
    assert all(v[3] >= 1 for v in O)                                                  # F2: outside v4 >= 1
    assert S.get((5, 2, 0, 7), 0) >= 13                                               # F3: P0 of type (5,2,0,7)
    assert sum(c for v, c in S.items() if v[3] == 5) <= 1                             # F4: at most one S-point with v4 = 5
    assert sum(c*(k - v[3]) for v, c in S.items()) == k*s - 4*t4 == 8                 # F5: deficit 8
    n1 = sum(c for v, c in O.items() if v[3] == 1); n5 = sum(c for v, c in S.items() if v[3] == 5)
    assert n1 + n5 == 1                                                               # F6: exactly one defect
    assert sum(c for v, c in O.items() if v[3] >= 3) in (82, 83)                     # F7: 82..83 outside with v4 = 3
    assert all(v[2] <= 3 for v in S)                                                  # v3 <= t3 = 3 (trivial)
print(f'lemma-free: {len(XS)} integer level-1 x; F1-F7 hold for all of them')
U = sorted({v for x in XS for v in Sty(x)}); print('  S-types (union):', U)
if len(sys.argv) > 2:
    e = json.load(open(sys.argv[2])); assert e.get('lemmas')
    TE = [(a, tuple(v)) for a, v in e['types']]
    sv = [x['x'] for x in e['xs'] if 'sol' in x]
    UL = sorted({TE[q][1] for x in sv for q, c in enumerate(x) if c and TE[q][0] == 1})
    print(f'LEMMAS=1: {len(e["xs"])} x, {len(sv)} level-2 survivors; S-types (union):', UL)
    assert all(v[0] >= 3 for v in UL) and set(UL) <= set(U)                          # = lemma-free union + v1 >= 3 (P1)
    assert set(UL) == {v for v in U if v[0] >= 3}
