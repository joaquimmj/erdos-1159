"""Facts for q = 13, (k, s, t4) = (8, 26, 48) (NOTE.md §1), exact integer arithmetic only (stdlib).
usage: python3 facts826.py [cert_8_26_48_noT.json]
 Reads compute/c826_t48/l2_T99.txt (item.py, TMAX = 99 = no Lemma T filter, root bound 1188 vacuous; lemma-free),
 compute/c826_t48/l2_T4.txt (TMAX = 4) and results/counting/l2box2526/level2_T3.txt (TMAX = 3; that file keeps only the SURVHASH): the SURV lines of 8-26-48
 (format 'SURV 8-26-48 <i> <q:count,...>', q = index in the type list of l2bb.setup), checks each SURVHASH and that the
 three survivor lists are identical (TMAX = 3: by its SURVHASH).  The optional file is the no-filter certificate (sha256 prefix 2868664cd6a5d92e, the
 'cert=' of l2_T99.txt, whose verify_l2bbC4.py said VERIFIER-OK); its 57 level-1 vectors are compared with an independent
 enumeration done here, and its uncertified entries with the SURV lines.
Tiers (what each fact needs):
 A0 : the spectrum equations (E0)-(E2), the per-point identities and minimality (a tangent at every S-point); no LP;
 A  : all 57 integer level-1 vectors (enumerated here independently; = the certificate's list);
 B  : the 24 level-2 survivors (A + 33 exactly verified level-2 certificates, lemma-free, no Lemma T filter, no root bound);
      identical with TMAX = 3 and TMAX = 4, so Lemma T adds nothing at level 2 here.
 T4 : Lemma T at s = 26 with TMAX = 4 (T5 transfer, reviewed by agents; TMAX = 6 by hand, unreviewed; TMAX = 3 one program).
      Not used by run.sh (NOTE.md §3)."""
import sys, os, json, itertools, hashlib
from math import comb
p, k, s, t4 = 13, 8, 26, 48; N = p*p + p + 1
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../..'))

# ---- A0: spectrum (E0) sum t = N, (E1) sum i t_i = (p+1) s, (E2) sum i(i-1) t_i = s(s-1): unique, t3 = 0
ts = []
for t3 in range(N + 1):
    r2 = s*(s-1) - 6*t3 - 12*t4
    if r2 < 0 or r2 % 2: continue
    t2 = r2 // 2; t1 = (p+1)*s - 2*t2 - 3*t3 - 4*t4
    if t1 >= 0 and t1 + t2 + t3 + t4 == N: ts.append((t1, t2, t3, t4))
assert ts == [(98, 37, 0, 48)]; t = ts[0]
print(f'A0: spectrum unique t = {t}: t3 = 0, every line meets S in 1, 2 or 4 points')
# type list exactly as verify_l2bbC4.py (lemma-free)
T = [(1, v) for v in itertools.product(range(p+2), repeat=4) if sum(v) == p+1 and v[0] >= 1 and v[1]+2*v[2]+3*v[3] == s-1 and v[3] <= k] \
  + [(0, v) for v in itertools.product(range(p+2), repeat=4) if sum(v) == p+1 and v[0]+2*v[1]+3*v[2]+4*v[3] == s]
assert len(T) == 42
S3 = [(1, 7, 0, 6), (3, 4, 0, 7), (5, 1, 0, 8)]; O5 = [(2, 12, 0, 0), (4, 9, 0, 1), (6, 6, 0, 2), (8, 3, 0, 3), (10, 0, 0, 4)]
# per point: v1+v2+v3+v4 = p+1 and (S) v2+2v3+3v4 = s-1, (outside) v1+2v2+3v3+4v4 = s.  With v3 = 0 (t3 = 0):
# S: v2 = 25 - 3 v4, v1 = 2 v4 - 11 >= 1 (tangent, minimality) -> v4 in {6,7,8} (v4 <= k = 8);  outside: v2 = 12 - 3 v4, v1 = 2 + 2 v4.
assert [v for b, v in T if b == 1 and v[2] == 0] == S3 and [v for b, v in T if b == 0 and v[2] == 0] == O5
assert all(v[0] == 2*v[3] - 11 for v in S3) and all(v[0] == 2 + 2*v[3] for v in O5)
print('A0: S-types (1,7,0,6), (3,4,0,7), (5,1,0,8) (v4 = 6, 7, 8; v1 = 2 v4 - 11 >= 1); outside types', O5)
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
# row 'sum over all points of v3' = (p+1) t3 = 0, so every type with v3 >= 1 has x = 0 in every level-1 vector:
assert rhs[2 + 2*2] == 0 and all(R[q][2 + 2*2] >= 1 for q in range(len(T)) if T[q][1][2] >= 1)
iS = [T.index((1, v)) for v in S3]; iO = [T.index((0, v)) for v in O5]

# ---- A: independent enumeration of all integer level-1 vectors
X = []
for a, b in itertools.product(range(s + 1), repeat=2):
    c = s - a - b
    if c < 0: continue
    x = [0]*len(T); x[iS[0]], x[iS[1]], x[iS[2]] = a, b, c
    # rows that involve only S-points (v_i * [in S], i = 1..4) must hold for the S-part alone
    if any(sum(R[q][3 + 2*i]*x[q] for q in iS) != rhs[3 + 2*i] for i in range(4)): continue
    sp2 = sum(comb(v[3], 2)*x[iS[j]] for j, v in enumerate(S3))
    for x3 in range(N - s + 1):
        for x4 in range(N - s + 1 - x3):
            x2 = comb(t4, 2) - sp2 - 3*x3 - 6*x4          # row C(v4,2): sum over all points = C(t4,2)
            x1 = (p+1-4)*t4 - 2*x2 - 3*x3 - 4*x4          # outside sum of v4 = (p+1) t4 - 4 t4
            x0 = (N - s) - x1 - x2 - x3 - x4
            if min(x0, x1, x2) < 0: continue
            y = list(x)
            for q, v in zip(iO, (x0, x1, x2, x3, x4)): y[q] = v
            if level1(y): X.append(tuple(y))
Sty = lambda x: {T[q][1]: c for q, c in enumerate(x) if c and T[q][0] == 1}
Oty = lambda x: {T[q][1]: c for q, c in enumerate(x) if c and T[q][0] == 0}
assert len(X) == 57, len(X)
for x in X:
    S_ = Sty(x); a, b, c = (S_.get(v, 0) for v in S3)
    assert set(S_) <= set(S3) and set(Oty(x)) <= set(O5)
    assert 2*a + b == k*s - 4*t4 == 16 and c == 10 + a and 0 <= a <= 8      # (E1) deficit 16; P0 of type (5,1,0,8) exists
cnt = lambda x, v: Oty(x).get(v, 0)
o3 = lambda x: cnt(x, O5[3]) + cnt(x, O5[4])
print(f'A: {len(X)} integer level-1 vectors (independent enumeration); #(1,7,0,6) in {sorted({Sty(x).get(S3[0], 0) for x in X})}, '
      f'#outside (2,12,0,0) in {sorted({cnt(x, O5[0]) for x in X})}, #outside v4 = 4 in {sorted({cnt(x, O5[4]) for x in X})}')

# ---- B: survivors (three runs: TMAX = 99 (no filter), 4, 3)
def surv(fn):
    L = [l.strip() for l in open(fn) if l.startswith('SURV 8-26-48 ')]
    H = [l.split() for l in open(fn) if l.startswith('SURVHASH 8-26-48 ')]
    assert len(L) == 24 and H and H[0][2] == 'n=24' and H[0][4] == 'sha256=' + hashlib.sha256('\n'.join(L).encode()).hexdigest()[:16]
    return L
L99 = surv(os.path.join(HERE, 'l2_T99.txt')); L4 = surv(os.path.join(HERE, 'l2_T4.txt'))
H3 = [l.split() for l in open(os.path.join(REPO, 'results/counting/l2box2526/level2_T3.txt')) if l.startswith('SURVHASH 8-26-48 ')]
assert L99 == L4 and H3[0][2] == 'n=24' and H3[0][4] == 'sha256=' + hashlib.sha256('\n'.join(L99).encode()).hexdigest()[:16]  # the repo file keeps only the hash
ln = [l for l in open(os.path.join(HERE, 'l2_T99.txt')) if l.startswith('ITEM 8-26-48 ')][0]
assert 'tmax=99' in ln and 'x=57 certified=33 survivors=24' in ln and 'VERIFIER-OK' in ln and 'unconditional (no lemma filters)' in ln and 'x <= 1188' in ln
SV = []
for i, l in enumerate(L99):
    f = l.split(); assert f[2] == str(i)
    x = [0]*len(T)
    for qc in f[3].split(','): q, c = map(int, qc.split(':')); x[q] = c
    assert level1(x) and tuple(x) in set(X); SV.append(tuple(x))
for x in SV:
    S_, O_ = Sty(x), Oty(x)
    assert O_.get(O5[0], 0) == 0                                  # B1: no outside point with v4 = 0  (--outv4 1)
    assert S_.get(S3[0], 0) <= 7                                  # B2: at most 7 S-points with v4 = 6   (--n5max 7)
    assert 143 <= o3(x) <= 152                                    # B3: 143 <= #(outside, v4 >= 3) <= 152 (--out3)
    assert cnt(x, O5[1]) <= 3 and 3 <= cnt(x, O5[2]) <= 14 and 16 <= cnt(x, O5[4]) <= 23   # B4 (--outcnt)
print(f'B (24 survivors; identical SURV lines and SURVHASH for TMAX = 99 (no filter), 4, 3):')
print(f'  outside (2,12,0,0): {sorted({cnt(x, O5[0]) for x in SV})} -> every outside point lies on a 4-secant;'
      f' #(1,7,0,6) in {sorted({Sty(x).get(S3[0], 0) for x in SV})}; #outside v4>=3 in [{min(map(o3, SV))},{max(map(o3, SV))}];'
      f' #outside v4=1 in {sorted({cnt(x, O5[1]) for x in SV})}; v4=2 in [{min(cnt(x, O5[2]) for x in SV)},{max(cnt(x, O5[2]) for x in SV)}];'
      f' v4=4 in [{min(cnt(x, O5[4]) for x in SV)},{max(cnt(x, O5[4]) for x in SV)}]')
print('  (level-1 vectors that violate B1: ' + str(sum(1 for x in X if cnt(x, O5[0]) > 0)) + ', all certified)')

if len(sys.argv) > 1:
    raw = open(sys.argv[1], 'rb').read(); assert hashlib.sha256(raw).hexdigest()[:16] == '2868664cd6a5d92e', 'not the verified file'
    d = json.loads(raw); assert (d['p'], d['k'], d['s'], tuple(d['t'])) == (p, k, s, t) and [(a, tuple(v)) for a, v in d['types']] == T
    assert d.get('tmax') == 99 and d.get('cubebox') == 1188 and not d.get('lemmas')
    XS = [tuple(e['x']) for e in d['xs']]; assert sorted(XS) == sorted(X), 'certificate list != independent enumeration'
    assert all(('u' in e) != ('sol' in e) for e in d['xs']) and sorted(tuple(e['x']) for e in d['xs'] if 'sol' in e) == sorted(SV)
    print(f'certificate: its {len(XS)} level-1 vectors = the independent enumeration; uncertified entries = the 24 SURV lines')
print('all assertions passed')
