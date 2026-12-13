"""Driver for (iii): primes 11, 13, 17, 19 and controls q = 9, 27; window centre s = 2q .. 2q+5.
For each s: F = greedy blocking set with max load 5, then 6, then 7 (up to 4 tries each; tries 3-4 fall back to a CP-SAT blocking set with that load cap), U by CP-SAT.
Stops at the first feasible F.  Usage: python3 sweep.py secs [sec2] [q list]"""
import sys, random
from common import PG, U_range
from relaxF import greedy_blocking, solveU, loads, sat_blocking
secs = float(sys.argv[1]); sec2 = len(sys.argv) > 2 and sys.argv[2] == 'sec2'
qs = [int(a) for a in sys.argv[3:]] or [11, 13, 17, 19, 9, 27]
for q in qs:
    G = PG(q)
    for s in range(2*q, 2*q+6):
        if U_range(q, s) is None:
            print(f"q={q} s={s}: no moment-feasible type"); continue
        rnd = random.Random(q*1000+s); done = False; log = []
        for cap in (5, 6, 7):
            for k in range(4):
                F = greedy_blocking(G, s, rnd, cap)
                if F is None and k >= 2: F = sat_blocking(G, s, cap, secs, seed=k)   # greedy failed: CP-SAT for F
                if F is None: log.append(f"cap{cap}:noF"); continue
                st, U, (t, r, Umin, Umax) = solveU(G, F, s, secs, sec2, seed=k)
                x = loads(G, F)
                log.append(f"cap{cap}:{st}")
                if U:
                    print(f"q={q} s={s} a={s-2*q:+d} t={t} r={r} |U|in[{Umin},{Umax}] sec2={sec2} FEASIBLE: "
                          f"F maxload={max(x)} hist={[x.count(j) for j in range(max(x)+1)]} |U|={len(U)} E={len(U)-t*(q+1)} "
                          f"(Emin={Umin-t*(q+1)}, 7q/3={7*q/3:.1f})  log={log}", flush=True)
                    done = True; break
            if done: break
        if not done: print(f"q={q} s={s} a={s-2*q:+d} sec2={sec2} not found: {log}", flush=True)
