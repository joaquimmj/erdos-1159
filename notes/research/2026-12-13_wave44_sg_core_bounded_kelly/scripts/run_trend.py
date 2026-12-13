"""Step 2: SGcore on repo cap-5 witnesses (p = 19..43) and cap-6/7/8 witnesses (p = 47..193).
Records value, proven bound, status, line spectrum of the optimal core, and the witness max load."""
import sys, os, json, collections, time
sys.dont_write_bytecode = True
from pg2 import GF, read_triples, line_loads
from sgcore import core, maxload
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")
N = lambda *a: os.path.join(R, "notes", "research", *a)
mode = sys.argv[1]
rows = []
if mode == "cap5":
    D = N("2026-12-10_wave16_nearcube_ratio_cap5data", "W16-cap5data", "wit")
    fs = sorted(os.listdir(D))
    jobs = [(os.path.join(D, f), int(f.split("_")[1])) for f in fs if int(f.split("_")[1]) >= 23]
    jobs += [(os.path.join(D, f), 19) for f in fs if f.startswith("PG2_19_")][:20]
    jobs += [(N("2026-12-11_sweep_p41_151", "witnesses", "p41_K5.txt"), 41)]
    tl = 15.0
else:
    jobs = [(N("2026-12-12_wave32_mobius_helfgott", "data", "PG2_47_cap6_129pts.txt"), 47)]
    WD = N("2026-12-11_sweep_p41_151", "witnesses")
    jobs += sorted([(os.path.join(WD, f), int(f[1:].split("_")[0])) for f in os.listdir(WD) if "K7" in f], key=lambda x: x[1])
    KD = N("2026-12-12_wave24_kcensus", "witnesses")
    jobs += sorted([(os.path.join(KD, f), int(f[1:].split("_")[0])) for f in os.listdir(KD) if "K8" in f], key=lambda x: x[1])
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 40.0
for path, p in jobs:
    F = GF(p); P = read_triples(path, p)
    t0 = time.time()
    ll = line_loads(F, P)
    c = core(F, P, tl)
    r = dict(file=os.path.basename(path), p=p, n=len(P), lo=int(ll.min()), hi=int(ll.max()), core=c["value"],
             bound=c["bound"], status=c["status"], spec=c["spec"], secs=round(time.time() - t0, 1))
    rows.append(r)
    print(r, flush=True)
json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", f"trend_{mode}.json"), "w"), indent=1, default=str)
by = collections.defaultdict(list)
for r in rows:
    by[r["p"]].append(r["core"])
for p in sorted(by):
    print("p", p, "SGcore histogram", dict(collections.Counter(by[p])))
