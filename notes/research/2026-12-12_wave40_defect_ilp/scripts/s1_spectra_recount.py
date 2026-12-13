"""Variant (3): recount the open (k, s, t4) spectra of the cap-4 pipeline at p = 17, 19 after adding
 (a) the Ball t-fold row on U = {lines with >= 2 points of S} (Ball 1996, Thm 4.2; W37-mine-blocking Result A),
     recomputed here from scratch on every open spectrum, and
 (b) the exact-certificate Cor T* removals of W32-target-cap4 (deepen_out/tstar_certs.jsonl, exact_ok only).
Input: results/counting/final_status_p{17,19}.txt (level-1 Farkas + level-2 certificates already applied).
Spectrum from (s, t4): t1+t2+t3+t4 = N, sum i t_i = s(p+1), sum i(i-1) t_i = s(s-1).
Ball row: T = s-p-1, t = ceil(T/3); for 2 <= t < p/2: |U| = t2+t3+t4 >= (t+1/2)(p+1); for t > p/2: >= (t+1)p.
Writes ../data/s1_spectra_recount.json."""
import os, re, json
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..'))
CNT = os.path.join(REPO, 'results', 'counting')
W32 = os.path.join(REPO, 'notes', 'research', '2026-12-12_wave32_target_cap4', 'deepen_out', 'tstar_certs.jsonl')


def spectrum(p, s, t4):
    N = p * p + p + 1
    # unknowns t1,t2,t3: a) t1+t2+t3 = N-t4; b) t1+2t2+3t3 = s(p+1)-4t4; c) 2t2+6t3 = s(s-1)-12t4
    A, B, Cc = N - t4, s * (p + 1) - 4 * t4, s * (s - 1) - 12 * t4
    # b-a: t2+2t3 = B-A ; c/2: t2+3t3 = Cc/2
    t3 = F(Cc, 2) - (B - A); t2 = (B - A) - 2 * t3; t1 = A - t2 - t3
    return [t1, t2, t3, F(t4)]


def ball_ok(p, s, t):
    T = s - p - 1; f = -(-T // 3)
    U = t[1] + t[2] + t[3]
    if f < 2 or f >= p:
        return True, None
    B = (f + F(1, 2)) * (p + 1) if 2 * f < p else F((f + 1) * p)
    return U >= B, (float(U), float(B), f)


out = {}
w32 = [json.loads(l) for l in open(W32)]
for p in (17, 19):
    txt = open(os.path.join(CNT, f'final_status_p{p}.txt')).read()
    alive = {(int(k), int(s)): [int(x) for x in t4.split(',')] for k, s, t4 in
             re.findall(r'k=(\d+) s=(\d+): open, t4 in \[([\d, ]+)\]', txt)}
    n0 = sum(len(v) for v in alive.values()); c0 = len(alive)
    ball_rm, w32_rm = [], []
    for (k, s), L in alive.items():
        for t4 in L:
            t = spectrum(p, s, t4)
            assert all(x.denominator == 1 and x >= 0 for x in t), (p, k, s, t4, t)
            ok, info = ball_ok(p, s, t)
            if not ok:
                ball_rm.append((k, s, t4, info))
    for d in w32:
        if d['p'] == p and d.get('exact_ok'):
            key = (d['k'], d['s'])
            if d['t'][3] in alive.get(key, []):
                w32_rm.append((d['k'], d['s'], d['t'][3]))
    rm = {(k, s, t4) for k, s, t4, _ in ball_rm} | set(w32_rm)
    new = {c: [t4 for t4 in v if (c[0], c[1], t4) not in rm] for c, v in alive.items()}
    new = {c: v for c, v in new.items() if v}
    n1 = sum(len(v) for v in new.values())
    sizes = sorted({s for _, s in new})
    out[p] = dict(open_spectra_before=n0, open_cases_before=c0, ball_removed=[list(x[:3]) + [x[3]] for x in ball_rm],
                  w32_tstar_removed=[list(x) for x in w32_rm], union_removed=sorted(map(list, rm)),
                  open_spectra_after=n1, open_cases_after=len(new), open_sizes_after=sizes,
                  closed_cases=sorted(map(list, set(alive) - set(new))))
    print(f'p={p}: spectra {n0} -> {n1} (cases {c0} -> {len(new)}); Ball removes {[x[:3] for x in ball_rm]}; '
          f'W32 T* removes {w32_rm}; open sizes {sizes[0]}..{sizes[-1]}')
json.dump(out, open(os.path.join(HERE, '..', 'data', 's1_spectra_recount.json'), 'w'), indent=1, default=str)
