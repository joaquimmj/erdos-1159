"""Step 2b: SGcore on cap-6/7/8 witnesses with the clause model (core2.exact), time limit per set."""
import sys, os, json
sys.dont_write_bytecode = True
from pg2 import GF, read_triples
from core2 import exact
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")
N = lambda *a: os.path.join(R, "notes", "research", *a)
tl = float(sys.argv[1])
jobs = [(N("2026-12-12_wave32_mobius_helfgott", "data", "PG2_47_cap6_129pts.txt"), 47)]
WD = N("2026-12-11_sweep_p41_151", "witnesses")
jobs += sorted([(os.path.join(WD, f), int(f[1:].split("_")[0])) for f in os.listdir(WD) if "K7" in f], key=lambda x: x[1])
KD = N("2026-12-12_wave24_kcensus", "witnesses")
jobs += sorted([(os.path.join(KD, f), int(f[1:].split("_")[0])) for f in os.listdir(KD) if "K8" in f], key=lambda x: x[1])
rows = []
for path, p in jobs:
    F = GF(p); P = read_triples(path, p)
    r = exact(F, P, tl); r.update(file=os.path.basename(path), p=p, n=len(P))
    rows.append(r); print(r, flush=True)
json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "trend_big_exact.json"), "w"), indent=1, default=str)
