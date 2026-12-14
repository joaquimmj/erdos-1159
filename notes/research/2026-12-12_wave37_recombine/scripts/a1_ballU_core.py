"""Attempt A1: Ball's t-fold bound on U = {lines of load >= 2} (valid on the whole window, W37-mine-blocking
Result A) combined with the window identity 8D = 24p+9-u^2 (u = 2s-4p-5, D = t2+t3), W1-A05 Thm 2 (case A)
(Core(p) is restricted to s >= 2p+1 by choice. Correction after review: Lemma Delta(ii) of the paper is the
squarefreeness of G and excludes no sizes; the Klein set has s = 21 < 2p at p = 11.)

(1) Closed form (Prop A1): with T = s-p-1 = 3t-r, r in {0,1,2}, 2 <= t <= (p-1)/2, Ball gives
    D >= ((2r+1)p + 2r + 3)/4, i.e.  u^2 <= (22-4r)p + 3 - 4r.     [uses t2 <= D only]
(2) Spectrum form: |U| = t2+t3+t4 = Q2 - Q3 + t4 with Q3 = s^2-(3p+4)s+3N, Q2 = (s^2-(2p+3)s+2N)/2,
    so Ball <=> t4 >= B - Q2 + Q3.   Applied to the open spectra of results/counting/final_status_p17/p19.
(3) Core(p) for p <= pmax: sizes s in the C = 4 window with an admissible spectrum, s >= 2p+1, not killed by
    W1-A05 Thm 2 (case A: D >= 3(p+1)/2) -- before and after the Ball row.
usage: python3 a1_ballU_core.py [pmax]   -> writes ../data/a1_ballU_core.json"""
import sys, os, re, json
from math import isqrt
from sympy import isprime, primerange

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..'))


def ball(t, p):
    # Ball 1996 Thm 1.2 (p > 3 prime, t-fold, 2 <= t < p); returns exact rational *2 to stay integral
    a = (2 * t + 1) * (p + 1)          # 2*(t+1/2)(p+1)
    b = 2 * (t + 1) * p
    return min(a, b)                    # = 2*B


def spectra(p, s):
    N = p * p + p + 1
    Q3 = s * s - (3 * p + 4) * s + 3 * N
    Q2x2 = s * s - (2 * p + 3) * s + 2 * N
    if Q2x2 % 2:
        return []
    Q2 = Q2x2 // 2
    out = []
    lo = max(0, -(-Q3 // 3))
    hi = Q2 // 3
    for t4 in range(lo, hi + 1):
        t2 = 3 * t4 - Q3; t3 = Q2 - 3 * t4; t1 = N - t2 - t3 - t4
        if min(t1, t2, t3) < 0:
            continue
        assert t1 + 2 * t2 + 3 * t3 + 4 * t4 == s * (p + 1) and 2 * t2 + 6 * t3 + 12 * t4 == s * (s - 1)
        out.append((t1, t2, t3, t4))
    return out


def ball_ok(p, s, t):
    T = s - p - 1
    tf = -(-T // 3)
    if not (2 <= tf <= p):
        return True
    return 2 * (t[1] + t[2] + t[3]) >= ball(tf, p)


def caseA_kill(p, s, t):
    D = t[1] + t[2]
    return (s % 3) == ((1 - p) % 3) and 2 * D < 3 * (p + 1)


def core(p):
    rows = []
    lo_s = 2 * p + 1
    for s in range(lo_s, 3 * p + 3):
        sp = spectra(p, s)
        if not sp:
            continue
        D = sp[0][1] + sp[0][2]
        u = 2 * s - 4 * p - 5
        assert 8 * D == 24 * p + 9 - u * u
        alive0 = [t for t in sp if not caseA_kill(p, s, t)]
        alive1 = [t for t in alive0 if ball_ok(p, s, t)]
        T = s - p - 1; r = (-T) % 3
        closed = u * u <= (22 - 4 * r) * p + 3 - 4 * r   # Prop A1 necessary condition (t2 <= D)
        rows.append(dict(s=s, u=u, D=D, r=r, n_spec=len(sp), alive_before=len(alive0) > 0,
                         alive_after=len(alive1) > 0, closed_form_ok=closed))
    return rows


def spectra_q(p):
    path = os.path.join(REPO, 'results', 'counting', f'final_status_p{p}.txt')
    txt = open(path).read()
    N = p * p + p + 1
    out = []
    for k, s, t4s in re.findall(r'k=(\d+) s=(\d+): open, t4 in \[([\d, ]+)\]', txt):
        k, s = int(k), int(s)
        t4s = [int(x) for x in t4s.split(',')]
        Q3 = s * s - (3 * p + 4) * s + 3 * N
        Q2 = (s * s - (2 * p + 3) * s + 2 * N) // 2
        T = s - p - 1; tf = -(-T // 3)
        if 2 <= tf <= p:
            need2 = ball(tf, p) - 2 * (Q2 - Q3)          # 2*t4 >= need2
            keep = [x for x in t4s if 2 * x >= need2]
        else:
            need2 = None; keep = t4s
        out.append(dict(k=k, s=s, t4_open=t4s, t4_min_ball=(None if need2 is None else -(-need2 // 2)),
                        t4_after=keep, removed=sorted(set(t4s) - set(keep))))
    return out


if __name__ == '__main__':
    pmax = int(sys.argv[1]) if len(sys.argv) > 1 else 1009
    res = dict(description=__doc__.split('\n')[0], core={}, closed_form_check=[], q17=None, q19=None)
    bad = []
    for p in primerange(13, pmax + 1):
        rows = core(p)
        b = [r['s'] for r in rows if r['alive_before']]
        a = [r['s'] for r in rows if r['alive_after']]
        # closed form is necessary: every survivor must satisfy it
        for r in rows:
            if r['alive_after'] and not r['closed_form_ok']:
                bad.append((p, r['s']))
        res['core'][p] = dict(window_upper=[rows[0]['s'], rows[-1]['s']], core_before=len(b), core_after=len(a),
                              killed=sorted(set(b) - set(a)),
                              killed_u=[2 * s - 4 * p - 5 for s in sorted(set(b) - set(a))])
    res['closed_form_violations'] = bad
    for p in (17, 19):
        res[f'q{p}'] = spectra_q(p)
    json.dump(res, open(os.path.join(HERE, '..', 'data', 'a1_ballU_core.json'), 'w'), indent=1)
    tot_b = sum(v['core_before'] for v in res['core'].values()); tot_a = sum(v['core_after'] for v in res['core'].values())
    print('primes', len(res['core']), 'core sizes (s >= 2p+1) before', tot_b, 'after', tot_a, 'closed-form violations', bad[:5])
    for p in (13, 17, 19, 23, 31, 101, 397, 1009):
        if p in res['core']:
            v = res['core'][p]; print(p, v['window_upper'], v['core_before'], '->', v['core_after'], 'killed', v['killed'])
    for p in (17, 19):
        rem = [(d['k'], d['s'], d['removed']) for d in res[f'q{p}'] if d['removed']]
        print(f'q={p}: open cases', len(res[f"q{p}"]), 'spectra removed:', rem,
              'cases closed:', [(d['k'], d['s']) for d in res[f'q{p}'] if not d['t4_after']])
