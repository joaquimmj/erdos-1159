"""For each size s in the C = 4 window of PG(2,q), run the annealer (arcls t0) and record the smallest number of
external lines found among sets with all loads <= 4 (a heuristic upper bound on tau(q,s) = min t0; 0 means a
cap-4 blocking set was found).  Compares the upper half (s >= 2q+3) with the mirrored lower half s' = 4q+5-s.
Window: T1 window for 3 not dividing q, moment window otherwise.
Usage (from scripts/): python3 sweep_t0.py q seconds_per_size seed > ../out/t0_q.txt"""
import sys, math, subprocess
q = int(sys.argv[1]); secs = sys.argv[2]; seed = sys.argv[3]
if q % 3:
    lo = math.ceil((4*q+5-math.sqrt(16*q+17))/2); hi = math.floor((4*q+5+math.sqrt(16*q+17))/2)
else:
    lo = math.ceil((4*q+5-math.sqrt(24*q+9))/2); hi = math.floor((4*q+5+math.sqrt(24*q+9))/2)
res = {}
for s in range(lo, hi+1):
    out = subprocess.run(["nice", "-n", "19", "./arcls", f"../planes/pg{q}.txt", "t0", str(s), secs, seed, "3"],
                         capture_output=True, text=True).stdout.split("\n")
    t0 = int(out[0].split()[-1]); res[s] = t0
    print(f"q={q} s={s} a=s-2q={s-2*q} mint0_found={t0}", flush=True)
    if t0 == 0:
        print("set", out[1].split(None, 1)[1] if len(out[1].split()) > 1 else "", flush=True)
print("mirror pairs (s, 4q+5-s): t0(upper), t0(lower)")
for s in range(2*q+3, hi+1):
    m = 4*q+5-s
    print(f"  {s} {m}: {res.get(s)} {res.get(m)}")
