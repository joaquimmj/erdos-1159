"""Facts for q = 13, (k, s, t4) = (7, 24, 39), read off the level-2 survivors of compute/l2T24 (TMAX = 3).
usage: python3 facts739.py results/counting/l2T24/run_47508316774_tmax3.txt [p13_k7_s24_t39.json]
 1st file: the SURV lines of Actions run 47508316774 (format 'SURV 7-24-39 <i> <q:count,...>', q = index in the type list of
           l2bb.setup); their SURVHASH (sha256 of the joined lines) is checked.
 2nd file (optional): the certificate file written by l2bbT.py for 7-24-39 (not in the repo, 27 MB; regenerate with
           `TMAX=3 P=13 python3 compute/l2T24/l2bbT.py 7 24 39 f.json 400000`, ~8 min); accepted only if its sha256 prefix is
           73558a2cd38ff920, the 'cert=' of the run, whose verify_l2bbT.py said VERIFIER-OK (8015 x, 8004 certificates).
The type list is recomputed here (stdlib, same definition as verify_l2bbT.py, no lemma filter).  Integer checks only.
Tiers (what each fact needs):
 A  : all 8,015 integer level-1 vectors (double counting + the exact tree check of verify_l2bbT.py);
 A+T: A and T4 (TMAX = 3 is proved: at most 3 triple points on a 2-secant, so #outside points with v4 = 3 <= 3 t2 = 72);
 B  : the 11 level-2 survivors (A + TMAX = 3 inside the level-2 compositions + the 8,004 verified level-2 certificates);
 B+BB: B and the Blokhuis-Brouwer bound v1 >= 2q+1-s = 3 on S (published 1986; = Lemma P (P1); used as --tan 3)."""
import sys, json, itertools, hashlib
from math import comb
p, k, s, t4 = 13, 7, 24, 39; N = p*p + p + 1

# spectrum (E0)-(E2): unique
ts = []
for t3 in range(N + 1):
    r2 = s*(s-1) - 6*t3 - 12*t4
    if r2 < 0 or r2 % 2: continue
    t2 = r2 // 2; t1 = (p+1)*s - 2*t2 - 3*t3 - 4*t4
    if t1 >= 0 and t1 + t2 + t3 + t4 == N: ts.append((t1, t2, t3, t4))
assert ts == [(114, 24, 6, 39)]; t = ts[0]
T = [(1, v) for v in itertools.product(range(p+2), repeat=4) if sum(v) == p+1 and v[0] >= 1 and v[1]+2*v[2]+3*v[3] == s-1 and v[3] <= k] \
  + [(0, v) for v in itertools.product(range(p+2), repeat=4) if sum(v) == p+1 and v[0]+2*v[1]+3*v[2]+4*v[3] == s]
assert len(T) == 40 and T[24] == (1, (5, 2, 0, 7)) and T[25] == (1, (6, 0, 1, 7)) and T[39] == (0, (10, 1, 0, 3))
def row(b, v):
    R = [b, 1-b]
    for i in range(4): R += [v[i], v[i]*b]
    for i in range(4):
        for j in range(i, 4): R.append(v[i]*(v[i]-1)//2 if i == j else v[i]*v[j])
    return R
rhs = [s, N-s]
for i in range(4): rhs += [(p+1)*t[i], (i+1)*t[i]]
for i in range(4):
    for j in range(i, 4): rhs.append(t[i]*(t[i]-1)//2 if i == j else t[i]*t[j])
R = [row(*a) for a in T]
level1 = lambda x: all(sum(R[q][a]*x[q] for q in range(len(T))) == rhs[a] for a in range(len(rhs))) and any(x[q] for q in range(len(T)) if T[q][0] == 1 and T[q][1][3] == k)
Sty = lambda x: {T[q][1]: c for q, c in enumerate(x) if c and T[q][0] == 1}
Oty = lambda x: {T[q][1]: c for q, c in enumerate(x) if c and T[q][0] == 0}
nS = lambda x, f: sum(c for v, c in Sty(x).items() if f(v))
nO = lambda x, f: sum(c for v, c in Oty(x).items() if f(v))

# ---- survivors (tier B)
L = [l.strip() for l in open(sys.argv[1]) if l.startswith('SURV 7-24-39 ')]
H = [l.split() for l in open(sys.argv[1]) if l.startswith('SURVHASH 7-24-39 ')]
assert len(L) == 11 and H and H[0][2] == 'n=11' and H[0][4] == 'sha256=' + hashlib.sha256('\n'.join(L).encode()).hexdigest()[:16]
SV = []
for i, l in enumerate(L):
    f = l.split(); assert f[2] == str(i)
    x = [0]*len(T)
    for qc in f[3].split(','): q, c = map(int, qc.split(':')); x[q] = c
    assert level1(x); SV.append(x)
for x in SV:
    S, O = Sty(x), Oty(x)
    assert sum(S.values()) == s and sum(O.values()) == N - s and sum(c*v[3] for v, c in S.items()) == 4*t4
    assert {v[3] for v in S} == {5, 7}                                              # B1: v4 in {5,7} on S (none with 6)
    assert nS(x, lambda v: v[3] == 7) == 18 and nS(x, lambda v: v[3] == 5) == 6       # B1: 18 with v4 = 7, 6 with v4 = 5
    assert S[(5, 2, 0, 7)] == 12 and S[(6, 0, 1, 7)] == 6                              # B2: P0 types
    assert {v[3] for v in O} == {2, 3}                                              # B3: outside v4 in {2,3}
    assert nO(x, lambda v: v[3] == 3) == O[(10, 1, 0, 3)] == 72 == 3*t[1]               # B3: 72 triple points = 3 t2
    assert nO(x, lambda v: v[3] == 2) == 87
    assert sum(c*(k - v[3]) for v, c in S.items()) == k*s - 4*t4 == 12                # B4: deficit 12 (= (E1), all x)
    assert sum(c*v[2] for v, c in S.items()) == 3*t[2]                                # flags (S-point, 3-secant) = 3 t3
    assert all(v[0] >= 1 for v in S)
US = sorted({v for x in SV for v in Sty(x)}); UO = sorted({v for x in SV for v in Oty(x)})
print(f'B (11 survivors, SURVHASH ok, level-1 equations ok): t = {t}')
print('  S-types (union):', US); print('  outside types (union):', UO)
print('  every survivor: v4 in {5,7} on S, 18 S-points with v4 = 7 (12 of type (5,2,0,7), 6 of type (6,0,1,7)), 6 with v4 = 5;')
print('  outside v4 in {2,3}: 72 of type (10,1,0,3) (= 3 t2, so every 2-secant carries exactly 3 by T4), 87 with v4 = 2; deficit 12')
BB = [i for i, x in enumerate(SV) if all(v[0] >= 3 for v in Sty(x))]
assert BB == [1]
xs = SV[1]
assert Sty(xs) == {(3, 4, 2, 5): 6, (5, 2, 0, 7): 12, (6, 0, 1, 7): 6}
assert Oty(xs) == {(8, 4, 0, 2): 30, (9, 2, 1, 2): 48, (10, 0, 2, 2): 9, (10, 1, 0, 3): 72}
print('B+BB (v1 >= 3 on S): only survivor 1:', sorted(Sty(xs).items()), sorted(Oty(xs).items()))
print('  so every S-point has type (3,4,2,5), (5,2,0,7) or (6,0,1,7)  (= --stypes of NOTE.md)')

# ---- all level-1 vectors (tier A, A+T), optional
if len(sys.argv) > 2:
    raw = open(sys.argv[2], 'rb').read(); assert hashlib.sha256(raw).hexdigest()[:16] == '73558a2cd38ff920', 'not the verified file'
    d = json.loads(raw); assert (d['p'], d['k'], d['s'], tuple(d['t'])) == (p, k, s, t) and [(a, tuple(v)) for a, v in d['types']] == T
    XS = [e['x'] for e in d['xs']]; assert len(XS) == 8015 and sum('sol' in e for e in d['xs']) == 11 and all(('u' in e) != ('sol' in e) for e in d['xs'])  # uncertified = survivors
    assert sorted(map(tuple, SV)) == sorted(tuple(e['x']) for e in d['xs'] if 'sol' in e)
    for x in XS:
        assert level1(x)
        assert Sty(x).get((5, 2, 0, 7), 0) >= 1                                       # A1: a point of type (5,2,0,7) exists
        assert nS(x, lambda v: v[3] == 7) >= 12                                         # A2
        assert 72 <= nO(x, lambda v: v[3] == 3) <= 78                                   # A3: >= 72 triple points
        assert all(v[3] >= 3 for v in Sty(x))                                           # A4: v4 >= 3 on S
    print(f'A (all {len(XS)} level-1 vectors): a (5,2,0,7) point always exists (min {min(Sty(x).get((5,2,0,7),0) for x in XS)});'
          f' #(6,0,1,7) min {min(Sty(x).get((6,0,1,7),0) for x in XS)}; v4 >= 3 on S; 72 <= #outside v4=3 <= 78')
    X72 = [x for x in XS if nO(x, lambda v: v[3] == 3) == 72]
    assert len(X72) == 120 and all(tuple(x) in set(map(tuple, X72)) for x in SV)
    for x in X72: assert {v[3] for v in Oty(x)} == {2, 3}                              # A+T: outside v4 >= 2
    print(f'A+T (T4: #outside v4=3 <= 72, so = 72): {len(X72)} vectors; all have outside v4 in {{2,3}};'
          f' S v4-sets {sorted({tuple(sorted({v[3] for v in Sty(x)})) for x in X72})};'
          f' with v1 >= 3 on S: {sum(all(v[0] >= 3 for v in Sty(x)) for x in X72)}')
print('all assertions passed')
