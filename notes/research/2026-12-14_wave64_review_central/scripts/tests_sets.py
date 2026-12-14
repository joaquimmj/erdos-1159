"""Exact finite-q tests of statements of the external notes (research/alteration, bf806bc):
double_defects.md, triple_defects.md, deficit.md, upper_repair.md, local_tail.md, on actual sets.

 DD   (double_defects sec.1; q = 1 mod 3, s = q+1 mod 3)   Z misses S; every Z point on exactly T tangents;
      sum_{tangents} z_L^2 <= 4 q z ;  z T^2 <= 4 q t1.     Reported (not claimed) for class C at q = 2 mod 3.
 RES  (triple_defects sec.1) pencil residues and the allowed patterns of exterior points on <= 2 defects.
 TA   (deficit Theorem A, finite form (3)) for t = 1..C+1: e = floor(sqrt(sum d(d+1))), if e < q - max(C,t)
      then s + e - t q >= q/2 - e/(2t).   Claimed for primes q > max(C,t) only.
 LT   (local_tail sec.2, exact pointwise/linewise form, class C)  for every defect line L:
      sum_{P in L} H(P) >= 9(D + q - 4(q+1)) + 3 * sum_L g - 2 y_L,   H = 18 I - 36 + 9 N + (R-B)^2.
 DATA central quantities: D, t2, t3, z0, z1, z2, Z = z2/q^2, a b/3, 6 z0 + z2 vs q^2/18, max two-pencil sum.
Usage: python3 -B tests_sets.py > ../out/tests_sets.txt"""
import sys, json, math, glob, collections
import numpy as np
W63 = '/home/user/erdos-1159/notes/research/2026-12-14_wave63_review_conic/scripts'
sys.path.insert(0, W63)
from plane import PG

def read(G, fn):
    return sorted(G.idx[G.normalize(tuple(map(int, l.split())))] for l in open(fn) if l.strip() and l[0] != '#')

fails = collections.defaultdict(list)
agg = collections.defaultdict(lambda: collections.defaultdict(list))

def thmA(q, s, load, C, prime, tag):
    """finite form (3) of deficit Theorem A. returns list of (t, e, status)."""
    out = []
    for t in range(1, C + 2):
        d = np.maximum(t - load, 0)
        tot = int((d * (d + 1)).sum())
        e = math.isqrt(tot)
        if q > max(C, t) and e < q - max(C, t):
            ok = 2 * t * (s + e - t * q) >= t * q - e      # s+e-tq >= q/2 - e/(2t)
            out.append((t, e, 'ok' if ok else 'VIOLATED'))
            if not ok:
                fails[('TA', q, 'prime' if prime else 'nonprime')].append((tag, s, t, e))
        else:
            out.append((t, e, 'vacuous'))
    return out

def analyse(G, S, prime, tag=''):
    q, N = G.q, G.N
    inS = np.zeros(N, bool); inS[list(S)] = True
    load = G.I[:, inS].sum(axis=1)
    C = int(load.max()); assert load.min() >= 1
    s = len(S)
    t = [int((load == i).sum()) for i in range(max(C, 4) + 1)]
    res = {'q': q, 's': s, 'C': C, 't': t}
    res['TA'] = thmA(q, s, load, C, prime, tag)
    if C > 4:
        return res
    t1, t2, t3, t4 = t[1], t[2], t[3], t[4]
    D = t2 + t3
    assert 8 * D == 24 * q + 9 - (2 * s - 4 * q - 5) ** 2
    r = G.I[load == 2].sum(axis=0); u = G.I[load == 3].sum(axis=0); Nd = r + u
    ext = ~inS
    c = (s - q - 1) % 3
    res.update(D=D, t1=t1, c=c)
    if q % 3:
        # RES
        if not (((r + 2 * u) % 3) == np.where(inS, (c + q) % 3, c)).all():
            fails[('RES', q)].append(tag)
        low = ext & (Nd <= 2)
        for P in np.nonzero(low)[0]:
            pat = (int(r[P]), int(u[P]))
            if c == 0:
                ok = pat in ((0, 0), (1, 1))
            else:
                red = (1, 0) if c == 1 else (0, 1)        # label c: load c+1
                blue2 = (0, 2) if c == 1 else (2, 0)
                ok = pat in (red, blue2)
            if not ok:
                fails[('RES-pattern', q)].append((tag, pat, c))
    z0 = int((ext & (Nd == 0)).sum()); z1 = int((ext & (Nd == 1)).sum()); z2 = int((ext & (Nd == 2)).sum())
    res.update(z0=z0, z1=z1, z2=z2)
    key = (q, c if q % 3 else 'char3', s)
    A = agg[key]
    A['n'].append(1); A['D'].append(D); A['t2'].append(t2); A['t3'].append(t3)
    A['z0'].append(z0); A['z1'].append(z1); A['z2'].append(z2)
    srt = np.sort(Nd)[::-1]
    A['pair'].append(int(srt[0] + srt[1])); A['maxN'].append(int(srt[0]))
    if (q % 3 and c == 0) or (q % 3 == 0 and s % 3 == 1):
        # DD (for 3 | q and s = 1 mod 3 all pencil residues vanish; reported as a control only)
        Z = (Nd == 0)
        z = int(Z.sum())
        zinS = int((Z & inS).sum())
        T = q + 1 - (s - q - 1) // 3
        tang = np.nonzero(load == 1)[0]
        zL = G.I[tang][:, Z].sum(axis=1)
        tcount = G.I[tang][:, Z].sum(axis=0) if z else np.array([])
        sumsq = int((zL ** 2).sum())
        okZ = (zinS == 0) and (z == 0 or (tcount == T).all())
        ok1 = sumsq <= 4 * q * z
        ok2 = z * T * T <= 4 * q * t1
        A['DDslack'].append((4 * q * t1 - z * T * T, 4 * q * z - sumsq, z))
        cl = ('DD', q, 'claimed' if q % 3 == 1 else 'not-claimed(q != 1 mod 3)')
        A['DDok'].append(ok1 and ok2 and okZ)
        if q % 3 and not (ok1 and ok2 and okZ):
            fails[cl].append((tag, s, z, T, t1, sumsq, okZ))
        # LT
        I2 = ext & (Nd == 2)
        H = 18 * I2.astype(int) - 36 + 9 * Nd + (r - u) ** 2
        base = 9 * (D + q - 4 * (q + 1))
        mins = []
        for l in np.nonzero((load == 2) | (load == 3))[0]:
            pts = G.Lpts[l]
            sg = (q + 1) + (t2 - 1) - t3 if load[l] == 2 else (q + 1) + (t3 - 1) - t2
            g = (r - u)[pts].sum() if load[l] == 2 else (u - r)[pts].sum()
            assert g == sg and Nd[pts].sum() == D + q
            lhs = int(H[pts].sum()); rhs = base + 3 * sg - 2 * int(load[l])
            mins.append(lhs - rhs)
            if lhs < rhs:
                fails[('LT', q)].append((tag, s, int(l), lhs, rhs))
        A['LTmin'].append(min(mins) if mins else None)
        A['Hsum'].append(int(H.sum()))
    return res

print("== cap-4 sets ==")
sets = json.load(open('../out/sets.json'))
extra16 = [json.load(open(f)) for f in sorted(glob.glob('../out/q16_s*.json'))]
if extra16:
    sets['16'] = extra16
TAstat = collections.Counter()
for qs in sorted(sets, key=int):
    q = int(qs); G = PG(q); prime = (q == G.F.p)
    for i, S in enumerate(sets[qs]):
        res = analyse(G, S, prime, tag=f'q{q}#{i}')
        for (t, e, st) in res['TA']:
            TAstat[(q, 'prime' if prime else 'nonprime', t, st)] += 1
print("TA (deficit Thm A finite form) counts  (q, field, t, status): n")
for k in sorted(TAstat):
    print("  ", k, TAstat[k])
print("\nper (q, c = s-q-1 mod 3, s): n | D | t2 range | t3 range | z0 range | z1 range | z2 range | max N | max two-pencil sum")
for key in sorted(agg, key=str):
    A = agg[key]; rng = lambda v: f"{min(v)}..{max(v)}"
    print("  ", key, len(A['n']), '| D', A['D'][0], '| t2', rng(A['t2']), '| t3', rng(A['t3']), '| z0', rng(A['z0']), '| z1', rng(A['z1']),
          '| z2', rng(A['z2']), '| maxN', rng(A['maxN']), '| pair', rng(A['pair']))
print("\nclass C (c = 0): DD = Fourier bound of double_defects sec.1, LT = local_tail sec.2 line inequality")
for key in sorted(agg, key=str):
    A = agg[key]
    if 'DDok' not in A: continue
    q = key[0]
    sl = A['DDslack']
    print("  ", key, 'n', len(A['n']), 'DD all ok:', all(A['DDok']) if key[0] % 3 else 'n/a (3|q)', '| z range', min(x[2] for x in sl), max(x[2] for x in sl),
          '| min slack 4q t1 - z T^2:', min(x[0] for x in sl), '| min slack 4qz - sum zL^2:', min(x[1] for x in sl),
          '| LT min slack:', min(x for x in A['LTmin'] if x is not None) if any(x is not None for x in A['LTmin']) else None,
          '| 18Z-6 = Hsum/q^2 range: %.2f..%.2f' % (min(A['Hsum']) / q / q, max(A['Hsum']) / q / q))
print("\ncentral data vs the asymptotic constants (NOT tests: the o(.) terms are not explicit)")
for key in sorted(agg, key=str):
    q, c, s = key
    if c == 'char3': continue
    A = agg[key]
    if abs(A['D'][0] - 3 * q) > 2: continue
    print("  ", key, 'D', A['D'][0], 'min(t2,t3) min over sets', min(min(a, b) for a, b in zip(A['t2'], A['t3'])), ' q/2=%.1f 3q/4=%.2f' % (q / 2, 3 * q / 4),
          '| (6 z0+z2)/q^2 min %.3f (1/18=0.056)' % min((6 * a + b) / q / q for a, b in zip(A['z0'], A['z2'])),
          '| (3 z1+z2)/q^2 min %.3f' % min((3 * a + b) / q / q for a, b in zip(A['z1'], A['z2'])),
          '| z2/q^2 range %.3f..%.3f (9/128=0.070, 149/576=0.259, 0.2713; upper ab/3 in %.3f..%.3f)' % (
              min(A['z2']) / q / q, max(A['z2']) / q / q, min(a * b for a, b in zip(A['t2'], A['t3'])) / 3 / q / q, max(a * b for a, b in zip(A['t2'], A['t3'])) / 3 / q / q),
          '| max pair/q %.2f (claim 1.903)' % (max(A['pair']) / q))

print("\n== cap-5 witnesses (deficit Theorem A (2),(3)) ==")
for q, fn in [(13, 'q13_cap5.txt'), (13, 'q13_cap5_illes_pisinger24.txt'), (17, 'q17_cap5.txt'), (19, 'q19_cap5.txt')]:
    G = PG(q); S = read(G, '/home/user/erdos-1159/results/' + fn)
    res = analyse(G, S, True, tag=fn)
    al = res['s'] / q
    print("  ", fn, 's', res['s'], 'alpha %.3f' % al, 't_i', res['t'], 'TA:', res['TA'],
          '| t1/q^2 = %.3f vs (8/25)(5/2-alpha)_+^2 = %.4f' % (res['t'][1] / q / q, 0.32 * max(2.5 - al, 0) ** 2))

print("\n== q = 9 Baer subplane control for TA at t = 1 (primality) ==")
G = PG(9)
for S in sets['9']:
    if len(S) == 13:
        print("  ", analyse(G, S, False, 'q9 s13')['TA'][:2]); break

print("\nFAILURES:")
if not fails: print("  none")
for k, v in fails.items():
    print("  ", k, len(v), v[:4])
