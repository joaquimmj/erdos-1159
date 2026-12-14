"""Aligned-direction census (cofactor-free, W40 definition) on the stored prime witnesses p <= 139, on the char-3
and char-5 S_A sets (q = 9, 25, 27) and stored q = 9 sets, with the null model as random control.

For each set: verify loads on all lines (C := max load, min load >= 1 required); then
 (a) all-line scan (exact=False): the largest class size N_d (clean directions of one line with equal defect
     degree d) over all lines, overall and restricted to A2-admissible d; N_d is an upper bound for the
     cofactor-free aligned count on that line (alignment needs constant d0);
 (b) exact maximum aligned set on a sample of nsample lines (all lines only when the plane has at most
     nsample lines; the wave-55 census used nsample = 80), with the A2* bound B of the maximiser,
     and the null-model maximum (same lines, eps-profiles kept, defect intercepts re-drawn).
Output: ../out/census.jsonl (one record per set), printed summary lines.
Note (review R5, R10): a2core.analyse_line skips d0 = 0 (pure) classes and truncates classes at max_class = 60
(unused at p <= 139, no class exceeds 60); the review's corrected census includes d0 = 0 classes.
Usage: python3 run_witnesses.py [nsample] [filter-substring]"""
import os, sys, json, glob, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import a2core as A

RES, REPO = A.RES, A.REPO
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out')


def witness_files():
    L = []
    for f, q in [('q7_cap4.txt', 7), ('q11_cap4.txt', 11), ('q13_cap5.txt', 13), ('q17_cap5.txt', 17),
                 ('q19_cap5.txt', 19)]:
        L.append((os.path.join(REPO, 'results', f), q))
    pats = ['2026-12-10_wave3_sporadic_bohr/W3-sporadic/coords/p*_C6_s*.txt',
            '2026-12-10_wave4_upper_sweep/W4-upper-sweep/wit/p*.txt',
            '2026-12-10_wave15_growth_squareorder/W15-growth/wit/p*.txt',
            '2026-12-11_sweep_p41_151/witnesses/p*.txt',
            '2026-12-11_wave22_B_local_invariant_search/witnesses/p*.txt',
            '2026-12-13_wave47_cap6_p59_target/witnesses/p*.txt',
            '2026-12-13_wave50_cap6_71_73/witnesses/q*.txt',
            '2026-12-13_wave49_p103_partial_hesse/out/witnesses/p*.txt',
            '2026-12-13_wave52_asymmetric_witnesses/witnesses/p*.txt']
    for pat in pats:
        for f in sorted(glob.glob(os.path.join(RES, pat))):
            b = os.path.basename(f)
            q = int(''.join(ch for ch in b.split('_')[0][1:] if ch.isdigit()))
            if q <= 139:
                L.append((f, q))
    return L


def char_sets():
    """(label, F, S, C) for S_A(9), S_A(27), S_A(25) (Q = 5, cap 6) and stored q = 9 sets."""
    out = []
    for q in (9, 25, 27):
        F = A.Field(q)
        Q = F.p

        def pw(x, Q=Q, F=F):
            y = 1
            for _ in range(Q):
                y = int(F.mul[y, x])
            return y
        img = set(int(F.mul[pw(x), F.inv[x]]) for x in range(1, q))
        nu = next(x for x in range(1, q) if x not in img)
        S = {F.normalize((0, 1, 0))}
        for x in range(q):
            fx = pw(x)
            S.add(F.normalize((1, x, fx))); S.add(F.normalize((1, x, int(F.mul[nu, fx]))))
        S = np.array(sorted(S))
        out.append(('S_A(%d)' % q, F, S, None))
    W30 = os.path.join(RES, '2026-12-12_wave30_closure', 'data')
    F = A.Field(9); P = F.all_points()
    d = json.load(open(os.path.join(W30, 'sets_q9.json')))
    for i in (6, 10, 20):
        out.append(('q9_idx%d' % i, F, P[sorted(d[i])], None))
    return out


def census(label, F, S, nsample, seed=0, forceC=None):
    q = F.q
    t0 = time.time()
    Lall = F.all_points()
    ld = A.all_loads(F, S, Lall)
    nviol = None
    if forceC is not None:
        C = forceC; nviol = int(((ld < 1) | (ld > C)).sum())
    elif ld.min() < 1:
        return dict(label=label, q=q, s=len(S), skip='not blocking (min load %d)' % ld.min())
    else:
        C = int(ld.max())
    centre = (C * q + C + 1) / 2
    # (a) all-line class-size scan
    Ndmax, Ndadm, ncl = 0, 0, 0
    for Lv in Lall:
        r = A.analyse_line(F, S, Lv, C, exact=False)
        if r is None:
            continue
        Ndmax = max(Ndmax, r['Nd_max']); Ndadm = max(Ndadm, r['Nd_max_adm']); ncl = max(ncl, r['nclean'])
    ta = time.time() - t0
    # (b) exact on sampled lines
    rng = random.Random(seed)
    idx = list(range(len(Lall))) if (nsample is None or len(Lall) <= nsample) else rng.sample(range(len(Lall)), nsample)
    best, besta, nb, nba, pure = None, None, 0, 0, 0
    for i in idx:
        r = A.analyse_line(F, S, Lall[i], C, rng=random.Random(1000 + i))
        if r is None:
            continue
        pure = max(pure, r['pure'])
        if r['best'] and (best is None or r['best']['size'] > best['size']):
            best = dict(r['best'], line=i, e=r['e'], w=r['w'])
        if r['best_adm'] and (besta is None or r['best_adm']['size'] > besta['size']):
            besta = dict(r['best_adm'], line=i, e=r['e'], w=r['w'])
        nb = max(nb, r['null'] or 0); nba = max(nba, r['null_adm'] or 0)
    rec = dict(label=label, q=q, p=F.p, s=len(S), C=C, nviol=nviol, centre=centre, rel=round((len(S) - centre) / q, 3),
               thr59=round(5 * q / 9, 2), max_clean=ncl, Nd_max=Ndmax, Nd_max_adm=Ndadm, lines_exact=len(idx),
               pure=pure, best=best, best_adm=besta, null=nb, null_adm=nba,
               secs=round(time.time() - t0, 1), secs_scan=round(ta, 1))
    return rec


if __name__ == '__main__':
    ns = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    filt = sys.argv[2] if len(sys.argv) > 2 else ''
    os.makedirs(OUT, exist_ok=True)
    fn = os.path.join(OUT, 'census.jsonl')
    done = set()
    if os.path.exists(fn):
        done = {json.loads(l)['label'] for l in open(fn)}
    jobs = []
    if 'char' in filt or filt == '':
        jobs += char_sets()
    if filt == 'nearmiss':
        for f in sorted(glob.glob(os.path.join(OUT, 'nearmiss', 'nm_p*.txt'))):
            q = int(os.path.basename(f).split('_')[1][1:]); F = A.Field(q)
            jobs.append(('nearmiss/' + os.path.basename(f), F, A.read_coords(f, F), 4))
    elif filt != 'char':
        for f, q in witness_files():
            lab = os.path.relpath(f, RES)
            if filt and filt != 'prime' and filt not in lab:
                continue
            F = A.Field(q)
            jobs.append((lab, F, A.read_coords(f, F), None))
    for lab, F, S, fc in jobs:
        if lab in done:
            continue
        rec = census(lab, F, S, ns, forceC=fc)
        print(json.dumps(rec, default=float), flush=True)
        with open(fn, 'a') as g:
            g.write(json.dumps(rec, default=float) + '\n')
