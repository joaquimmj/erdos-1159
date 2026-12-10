#!/usr/bin/env python3
"""Adaptive group-invariant SAT sweep for blocking sets of PG(2,p) with cap K (one prime per chunk).
usage: sweep.py p "K1,K2" budget_seconds outdir
For each K (in the given order): phase A tries every candidate group with a short limit (TA s), stopping at the
first SAT; phase B gives the groups that timed out in A an equal share of the remaining per-K budget (<= TB s each).
Candidate groups: Singer subgroups C_d (with and without the Frobenius multiplier), Hesse G216 and its order-36
subgroup, Klein PSL(2,7), icosahedral A5, octahedral S4, tetrahedral A4 (whenever they exist mod p), with an
estimated number of point orbits in [NPMIN, NPMAX]."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gsweep
NPMIN, NPMAX, TA, TB = 15, 2500, 120, 6000

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]

def candidates(p):
    N = p * p + p + 1; out = []
    for d in divisors(N):
        out.append((N / (3 * d), f'singer:{d}:1'))
        if d > 1: out.append((N / d, f'singer:{d}:0'))
    out += [(N / 24, 'octa'), (N / 12, 'tetra')]
    if p % 3 == 1: out += [(N / 216, 'hesse'), (N / 36, 'hesse_sub')]
    if p % 7 == 1: out.append((N / 168, 'klein'))
    if p % 5 in (1, 4): out.append((N / 60, 'icosa'))
    return [s for e, s in sorted(out) if NPMIN <= e <= NPMAX]

def attempt(p, K, sp, T, od):
    f = f"{od}/p{p}_K{K}_{sp.replace(':', '_')}.txt"
    try: r = gsweep.run(p, K, sp, T, f)
    except Exception as e: r = f"RESULT p={p} K={K} spec={sp} ERROR {type(e).__name__}: {e}"
    print(r, flush=True)
    return r, f

if __name__ == '__main__':
    p = int(sys.argv[1]); Ks = [int(x) for x in sys.argv[2].split(',')]; budget = float(sys.argv[3]); od = sys.argv[4]
    os.makedirs(od, exist_ok=True); t0 = time.time()
    for ki, K in enumerate(Ks):
        kb = (budget - (time.time() - t0)) / (len(Ks) - ki); tK = time.time(); found = None; slow = []
        for sp in candidates(p):
            if time.time() - tK > kb: break
            r, f = attempt(p, K, sp, TA, od)
            if ' SAT ' in r: found = f; break
            if ' TIMEOUT ' in r: slow.append(sp)
        while found is None and slow and time.time() - tK < kb:
            T = min(TB, (kb - (time.time() - tK)) / len(slow))
            if T < 2 * TA: break
            sp = slow.pop(0)
            r, f = attempt(p, K, sp, T, od)
            if ' SAT ' in r: found = f
        print(f"FOUND p={p} K={K} file={found}" if found else f"NOTFOUND p={p} K={K}", flush=True)
        if found:
            print(f"WITNESS p={p} K={K} " + ";".join(l.strip() for l in open(found) if not l.startswith('#')), flush=True)
