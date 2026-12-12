"""U-only relaxation at p = 13: for each size s (<= 2p+1) of the moment window, take a moment-feasible type vector
with the largest |U|, find a small t-fold blocking set of PG(2,13) without a full line (CP-SAT minimisation,
t = ceil((s-p-1)/3)), and pad it with random points (never completing a line) to exactly |U| points.  A verified
set means that no statement using only (|U|, t, no full line) can exclude s.  Usage: python3 relax13.py [secs]"""
import sys, random
from ortools.sat.python import cp_model
from plane import pg2
from window import types

p = 13
secs = float(sys.argv[1]) if len(sys.argv) > 1 else 30
pts, lines, ptlines = pg2(p)
N = len(pts)
rnd = random.Random(7)
cache = {}
def small_tfold(t):
    if t in cache: return cache[t]
    m = cp_model.CpModel()
    v = [m.NewBoolVar(f"v{i}") for i in range(N)]
    for L in lines:
        m.Add(sum(v[i] for i in L) >= t); m.Add(sum(v[i] for i in L) <= p)
    m.Minimize(sum(v))
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 1; sv.parameters.max_time_in_seconds = secs
    sv.Solve(m)
    cache[t] = [i for i in range(N) if sv.Value(v[i])]
    return cache[t]

for s in range(p, 2*p+2):
    ts = types(p, s)
    if not ts: continue
    best = max(ts, key=lambda a: a[1]+a[2]+a[3])
    U = best[1]+best[2]+best[3]
    t = -(-(s-p-1)//3)
    B = set(small_tfold(t)); base = len(B)
    ld = [sum(1 for i in L if i in B) for L in lines]
    cand = [i for i in range(N) if i not in B]; rnd.shuffle(cand)
    for i in cand:
        if len(B) >= U: break
        if all(ld[j] < p for j in ptlines[i]):
            B.add(i)
            for j in ptlines[i]: ld[j] += 1
    ok = len(B) == U and min(ld) >= t and max(ld) <= p
    print(f"s={s} a={s-2*p:+d} t={t} maxtype={best} |U|max={U} (excess {U-t*(p+1)}) ball={(t+0.5)*(p+1)} "
          f"small t-fold found={base} (excess {base-t*(p+1)}) -> padded to |U|: {'verified' if ok else 'not reached'}", flush=True)
