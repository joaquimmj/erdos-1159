"""Window position, defect statistics and hole-leaving cover number kappa(S) for stored and
generated (1..4)-sets.  Usage: python3 analyze.py  -> out/analyze.txt"""
import os, sys, json, math, random
from pg import plane, read_txt, read_json_sets, loads, is_prime, W32DATA
from kappa import kappa_z, uncovered, hilbert, min_curve_degree

def stats(PL, S):
    q = PL.q; s = len(S); ld = loads(PL, S)
    assert min(ld) >= 1 and max(ld) <= 4
    t = [ld.count(i) for i in range(5)]
    D = t[2] + t[3]
    assert 8 * D == 24 * q + 9 - (2 * s - 4 * q - 5) ** 2
    Delta = set(li for li in range(PL.N) if ld[li] in (2, 3))
    Ss = set(S)
    delta = [sum(1 for li in PL.through[X] if li in Delta) for X in range(PL.N)]
    Z = [X for X in S if delta[X] == 0]
    Zout = [X for X in range(PL.N) if X not in Ss and delta[X] == 0]
    u = (2 * s - 4 * q - 5) / math.sqrt(24 * q + 9)
    return dict(q=q, s=s, t=t[1:], D=D, Dq=D / q, u=u, central=D >= 2 * q - 1,
                res=(s - 1) % 3, Z=len(Z), Zout=len(Zout),
                dmin_off=min(delta[X] for X in range(PL.N) if X not in Ss)), Delta

def kappa_all(PL, S, Delta, zs, tl):
    best = None; bestD = None; stat = set()
    for z in zs:
        L, lb, st = kappa_z(PL, S, z, tl=tl); stat.add(st)
        if L is not None and (best is None or len(L) < len(best[0])):
            best = (L, z, lb)
        L2, lb2, st2 = kappa_z(PL, S, z, restrict=Delta, tl=tl)
        if L2 is not None and (bestD is None or len(L2) < len(bestD[0])):
            bestD = (L2, z, lb2)
    return best, bestD, stat

def report(PL, S, label, out, tl=10.0, maxz=None):
    if maxz is None and PL.q >= 11:
        maxz = 3
    st, Delta = stats(PL, S)
    q = PL.q
    zs = S if maxz is None else random.Random(0).sample(S, min(maxz, len(S)))
    best, bestD, kst = kappa_all(PL, S, Delta, zs, tl)
    L = best[0]; l = len(L); lbk = best[2]; ZL = uncovered(PL, L)
    assert set(ZL) <= set(S)
    line = ('%-26s q=%2d s=%2d t=%s D=%2d D/q=%.2f u=%+.2f central=%d res=%d |Z|=%d |Zout|=%d mindelta_off=%d | '
            'kappa<=%d (lb %d) (2q-kappa=%d) |Z_L|=%d' % (label, q, st['s'], st['t'], st['D'], st['Dq'], st['u'], st['central'],
            st['res'], st['Z'], st['Zout'], st['dmin_off'], l, lbk, 2 * q - l, len(ZL)))
    if bestD is not None:
        line += ' kappaDelta=%d' % len(bestD[0])
    else:
        line += ' kappaDelta=inf'
    if is_prime(q) and l <= 2 * q - 2:
        k = (2 * q - 2 - l) // 2
        H = hilbert(PL, ZL, k); e = min_curve_degree(PL, ZL)
        line += ' k=%d H_Z(k)=%d<=|Z_L|/2:%s e=%d' % (k, H, H <= len(ZL) / 2, e)
    line += ' solver=%s' % ','.join(sorted(kst))
    print(line, flush=True); out.write(line + '\n'); out.flush()

if __name__ == '__main__':
    out = open(os.path.join(os.path.dirname(__file__), '..', 'out', 'analyze.txt'), 'w')
    for q, fn in [(7, 'q7_cap4.txt'), (7, 'q7_cap4_k5_s16.txt'), (7, 'q7_cap4_k5_s17.txt'),
                  (7, 'q7_cap4_k6_s19.txt'), (7, 'q7_cap4_k6_s20.txt'), (11, 'q11_cap4.txt')]:
        PL = plane(q); S = read_txt(os.path.join(W32DATA, fn), PL)
        report(PL, S, fn, out)
    for q in (8, 9, 16):
        PL = plane(q); seen = set()
        for k, S in enumerate(read_json_sets(q)):
            if tuple(S) in seen: continue
            seen.add(tuple(S))
            report(PL, S, 'sets_q%d#%d' % (q, k), out, tl=10.0, maxz=(None if q < 16 else 2))
    for p in (7, 11):
        fn = os.path.join(os.path.dirname(__file__), '..', 'out', 'gen_sets_p%d.json' % p)
        if not os.path.exists(fn): continue
        PL = plane(p)
        for s, sets in sorted(json.load(open(fn)).items(), key=lambda a: int(a[0])):
            for k, S in enumerate(sets):
                report(PL, S, 'gen_p%d_s%s#%d' % (p, s, k), out)
