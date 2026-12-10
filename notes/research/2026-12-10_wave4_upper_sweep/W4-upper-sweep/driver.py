#!/usr/bin/env python3
"""usage: driver.py p K timeout nPmin nPmax [maxspecs]  -- tries group specs in order of estimated #orbits, stops at first SAT."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gsweep

def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]

def specs(p):
    N = p * p + p + 1; out = []
    for d in divisors(N):
        out.append((N / (3 * d), f'singer:{d}:1'))
        if d > 1: out.append((N / d, f'singer:{d}:0'))
    for m in divisors(p - 1):
        if 1 < m <= 5:
            out.append((N / (6 * m * m), f'torus:{m}')); out.append((N / (3 * m * m), f'toruscyc:{m}'))
        if m > 2:
            out.append((N / m, f'cs:{m}')); out.append((N / (2 * m), f'csd:{m}'))
        out.append((N / (p * m), f'cb:{m}'))
    for m in divisors(p + 1):
        if m > 2:
            out.append((N / m, f'cn:{m}')); out.append((N / (2 * m), f'cnd:{m}'))
    out.append((N / 24, 'octa')); out.append((N / 12, 'tetra'))
    if p % 3 == 1: out.append((N / 216, 'hesse')); out.append((N / 36, 'hesse_sub'))
    if p % 7 == 1: out.append((N / 168, 'klein'))
    if p % 5 in (1, 4): out.append((N / 60, 'icosa'))
    return sorted(out)

if __name__ == '__main__':
    p, K = int(sys.argv[1]), int(sys.argv[2]); T = float(sys.argv[3]); lo, hi = float(sys.argv[4]), float(sys.argv[5])
    mx = int(sys.argv[6]) if len(sys.argv) > 6 else 999
    od = os.environ.get('OUTDIR', 'wit'); os.makedirs(od, exist_ok=True)
    n = 0
    for est, sp in specs(p):
        if not (lo <= est <= hi): continue
        n += 1
        if n > mx: break
        try:
            r = gsweep.run(p, K, sp, T, f"{od}/p{p}_K{K}_{sp.replace(':', '_')}.txt")
        except Exception as e:
            r = f"RESULT p={p} K={K} spec={sp} ERROR {type(e).__name__}: {e}"
        print(r, flush=True)
        if ' SAT ' in r: break
