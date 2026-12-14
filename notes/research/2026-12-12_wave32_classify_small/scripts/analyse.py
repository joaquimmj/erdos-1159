"""Collect sampled + repo sets, minimalise, compute invariants, group by fingerprint, stabilisers for small reps.
usage: python3 analyse.py  (run from the memo directory; writes out/all_invariants.jsonl, prints tables)"""
import json, glob, os, sys, random
import numpy as np
import geo, invariants as IV

REPO = os.path.join('..', '..', '..')
W16 = os.path.join(REPO, 'notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data')
Pc = {}
def plane(q): return Pc.setdefault(q, geo.Plane(q))

def read_txt(fn, q):
    P = plane(q)
    V = np.array([list(map(int, l.split()[:3])) for l in open(fn) if l.strip() and l[0] != '#'])
    return sorted(P.vec_index(V).tolist())

def minimalise(P, S, rng):
    S = list(S); rng.shuffle(S); ld = P.loads(S); cur = set(S)
    for j in S:
        if all(ld[l] >= 2 for l in P.pt_lines[j]):
            cur.discard(j); ld[P.pt_lines[j]] -= 1
    return sorted(int(j) for j in cur)

recs = []
for fn in sorted(glob.glob('out/samp_*.jsonl')):
    recs += [json.loads(l) for l in open(fn)]
rng = random.Random(7)
# repo sets: W16 local-search cap-5 sets at p = 13, 17, 19 (sizes up to 2.7p), Klein q=11, q=27 cap-4 set
for fn in sorted(glob.glob(W16 + '/raw/ls_p1[37]_s*.txt')):
    p = int(fn.split('_p')[1].split('_')[0])
    S = read_txt(fn, p); M = minimalise(plane(p), S, rng)
    recs.append(dict(q=p, C=5, size=len(M), S=M, src='W16raw:' + os.path.basename(fn), orig_size=len(S)))
recs.append(dict(q=11, C=4, S=read_txt(os.path.join(REPO, 'results/q11_cap4.txt'), 11), src='repo-klein'))
q27 = json.load(open(os.path.join(REPO, 'notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter/sets_q27.json')))
seen = set(); out = open('out/all_invariants.jsonl', 'w'); rows = []
for r in recs:
    q = r['q']
    if q == 27: continue
    key = (q, r['C'], tuple(r['S']))
    if key in seen: continue
    seen.add(key)
    P = plane(q); ld = P.loads(r['S'])
    assert ld.min() >= 1 and ld.max() <= r['C'], (r.get('src'), ld.min(), ld.max())
    inv = IV.invariants(P, r['S'], r['C'])
    if q <= 13 and (not r.get('src', '').startswith('W16') or len(rows) % 4 == 0): inv['max_conic'] = IV.max_conic(P, r['S'])
    r.update(inv)
    tg = np.array(inv['tangents'])
    r['tang_mod_p0'] = float(np.mean(tg % P.F.p == 0))
    r['T1_mod_p'] = inv['spec'][1] % P.F.p
    out.write(json.dumps(r) + '\n'); out.flush(); rows.append(r)
# fingerprints
fp = {}; stabcount = {}
for r in rows:
    k = (r['q'], r['C'], r['size'], tuple(r['spec']), tuple(r['tang_hist']), tuple(r['hilbert']), r.get('max_conic'))
    fp.setdefault(k, []).append(r)
print('q C size | spec | tangent hist | hilbert defect d=1..6 | maxconic | #samples | stab(rep)')
for k in sorted(fp, key=str):
    rep = fp[k][0]
    stab = ''
    nst = stabcount.get(k[:3], 0)
    if rep['size'] <= 22 and rep['q'] <= 13 and nst < 3:
        stabcount[k[:3]] = nst + 1
        _, nf, st = plane(rep['q']).frame_images(rep['S']); stab = st
    print(k[0], k[1], k[2], '|', list(k[3]), '|', list(k[4]), '|', rep['hdefect'], '|', k[6], '|', len(fp[k]), '|', stab, flush=True)
