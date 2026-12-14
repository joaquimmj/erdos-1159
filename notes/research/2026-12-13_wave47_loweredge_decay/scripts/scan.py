"""Driver for the group-invariant lower-edge scan, p = 43..101, C = 5..8.

For each prime p and group spec: for C = 8, 7, 6, 5 find the smallest G-invariant (1..C)-set, by descending SAT
calls starting from the bound B0 = 3p (B := found size - 1 until UNSAT or time-out). If B0 is UNSAT at cap C it is
UNSAT for every smaller cap, and the loop stops. Each line of the log:
  p spec C min=<size or None> proven=<True if the last call was UNSAT> calls
Witnesses with size <= 2p+5 are written to data/wit_p<p>_C<C>_<spec>_s<size>.txt.
usage: scan.py total_budget_s per_call_s per_group_s [primes...]"""
import sys, os, time, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gsat_size import prep, solve, write_set

MAXORB = int(os.environ.get('MAXORB', '150'))
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', 'data')
def divisors(n): return [d for d in range(1, n + 1) if n % d == 0]

def specs(p):
    s = []
    if p % 3 == 1: s += ['hesse', 'hesse_sub']
    if p % 7 == 1: s += ['klein']
    if p % 5 in (1, 4): s += ['icosa']
    s += ['octa']   # torus:2 is the same monomial S4; tetra, hesse36 and tiny groups time out (p = 43 pilot)
    N = p * p + p + 1
    s += ['singer:%d:1' % d for d in divisors(N) if 3 < d < N]
    s += ['torus:%d' % m for m in divisors(p - 1) if m >= 3]
    s += ['toruscyc:%d' % m for m in divisors(p - 1) if m >= 3]
    s += ['cnd:%d' % m for m in divisors(p + 1) if m >= 3]
    s += ['csd:%d' % m for m in divisors(p - 1) if m >= 3]
    s += ['nsf:%d' % m for m in (p + 1, 2 * (p + 1), 3 * (p + 1)) if (p * p - 1) % m == 0]
    return s

def main():
    total, per_call, per_group = map(float, sys.argv[1:4])
    primes = [int(x) for x in sys.argv[4:]]
    log = open(os.path.join(DATA, 'gscan.txt'), 'a')
    T0 = time.time()
    for p in primes:
        only = os.environ.get('ONLY'); excl = os.environ.get('EXCLUDE', '').split(',')
        for spec in (only.split(',') if only else specs(p)):
            if spec in excl: continue
            if time.time() - T0 > total: print('BUDGET EXHAUSTED', file=log, flush=True); return
            tg = time.time()
            try:
                d = prep(p, spec)
            except Exception as e:
                print(f'{p} {spec} PREP-FAIL {type(e).__name__}', file=log, flush=True); continue
            gmax = int(d['sizes'].max())
            if d['nP'] > MAXORB and spec not in ('octa', 'icosa'):
                print(f'{p} {spec} nP={d["nP"]} SKIPPED (too many orbits)', file=log, flush=True); continue
            for C in (8, 7, 6, 5):
                # first probe the window edge 2p+5; if that fails, restart from 3p (to measure the excess)
                best = None; proven = False; calls = 0; edge = None
                for B in (2 * p + 5, 3 * p):
                    if best is not None: break
                    proven = False
                    while time.time() - tg < per_group:
                        st, S = solve(d, C, B, per_call); calls += 1
                        if st == 'SAT':
                            best = len(S)
                            if best <= 2 * p + 5:
                                write_set(os.path.join(DATA, f'wit_p{p}_C{C}_{spec.replace(":", "-")}_s{best}.txt'), d, S, C)
                            B = best - 1
                        else:
                            proven = st.startswith('UNSAT'); break
                    if edge is None: edge = 'SAT' if best is not None else ('UNSAT' if proven else 'TIMEOUT')
                    if best is None and not proven: break
                print(f'{p} {spec} nP={d["nP"]} maxorb={gmax} C={C} edge2p+5={edge} min={best} proven={proven} calls={calls} '
                      f'excess={None if best is None else best - 2 * p} t={time.time() - tg:.1f}', file=log, flush=True)
                if best is None and proven: break   # none with cap C and |S| <= 3p -> none with smaller cap
    print('DONE %.0fs' % (time.time() - T0), file=log, flush=True)

if __name__ == '__main__':
    main()
