"""Is the characteristic special?  For each small-prime witness (W16 cap-5 sets p = 11..43 and the
cap-4/5 sets p = 7..19) and each matrix M_k (k = 3 and k = C), compute the l-defect
rank_Q - rank_l for every prime l < 200.  Compare the number of sets with defect at l = p with the
number at control primes l != p (same set, l in [p/2, 2p], l > C)."""
import sys, os, json, collections
sys.dont_write_bytecode = True
from sympy import primerange
from pg2 import GF, read_triples, line_loads
from prank import rich_rows, rank_mod, rank_Q
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "..", "..", "..", "..")
N = lambda *a: os.path.join(R, "notes", "research", *a)
D = N("2026-12-10_wave16_nearcube_ratio_cap5data", "W16-cap5data", "wit")
jobs = [(os.path.join(D, f), int(f.split("_")[1])) for f in sorted(os.listdir(D))]
jobs += [(N("2026-12-12_wave32_mobius_helfgott", "data", f), p) for f, p in
         [("q7_cap4.txt", 7), ("q11_cap4.txt", 11), ("q13_cap5.txt", 13), ("q17_cap5.txt", 17), ("q19_cap5.txt", 19)]]
ells = list(primerange(2, 200))
stat = {3: [0, 0.0, 0], "top": [0, 0.0, 0]}  # [hits at p, expected hits from controls, n tested]
rows_out = []
for path, p in jobs:
    F = GF(p); P = read_triples(path, p); n = len(P); C = int(line_loads(F, P).max())
    for key, k in ((3, 3), ("top", C)):
        rows = rich_rows(F, P, k)
        rq = rank_Q(rows, n)
        d = {l: rq - rank_mod(rows, n, l) for l in ells}
        ctrl = [l for l in ells if p / 2 <= l <= 2 * p and l != p and l > C]
        hit_p = d[p] > 0
        frac = sum(d[l] > 0 for l in ctrl) / len(ctrl)
        st = stat[key]; st[0] += hit_p; st[1] += frac; st[2] += 1
        rows_out.append(dict(file=os.path.basename(path), p=p, n=n, k=k, lines=len(rows), rankQ=rq,
                             defects={l: v for l, v in d.items() if v}))
for key, (h, e, t) in stat.items():
    print(f"M_{key}: sets {t}; sets with p-defect > 0: {h}; expected from control primes in [p/2,2p]: {e:.2f}")
big = collections.Counter(l for r in rows_out for l in r["defects"] if l > 7)
print("number of (set, k) pairs with l-defect > 0, l > 7:", dict(sorted(big.items())))
json.dump(rows_out, open(os.path.join(HERE, "..", "out", "ell_window.json"), "w"), indent=0)
