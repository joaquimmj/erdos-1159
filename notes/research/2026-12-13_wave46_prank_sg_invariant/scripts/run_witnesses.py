"""p-rank (and l-rank for control primes l) of the k-rich-line incidence matrix of S, on repo witnesses,
the KSzT 19-point F_11 set, and the char-3 YES sets.  Output: out/witnesses_small.json / out/witnesses_big.json (and .txt) and stdout table.
usage: python3 run_witnesses.py small|big"""
import sys, os, json, time
sys.dont_write_bytecode = True
from sympy import prevprime, nextprime, primerange
from pg2 import GF, read_triples, line_loads
import constructions as K
from prank import rich_rows, rank_mod, rank_Q, free_points
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "..", "..", "..", "..")
N = lambda *a: os.path.join(R, "notes", "research", *a)
mode = sys.argv[1]
KSZT = [(1,0,0),(1,0,1),(1,1,0),(1,1,8),(1,2,1),(1,2,2),(1,3,9),(1,3,10),(1,4,6),(1,4,9),(1,6,4),(1,6,8),(1,8,2),(1,8,6),(1,9,4),(1,9,10),(0,1,0),(0,1,1),(0,0,1)]


def analyse(name, F, P, ells):
    t0 = time.time()
    n = len(P); ll = line_loads(F, P); C = int(ll.max())
    out = dict(name=name, q=F.q, p=F.p, n=n, lo=int(ll.min()), C=C)
    for k in sorted({3, C}):
        rows = rich_rows(F, P, k)
        rq = rank_Q(rows, n)
        d = {l: rq - rank_mod(rows, n, l) for l in ells}
        out[f"k{k}"] = dict(lines=len(rows), free=free_points(rows, n), rankQ=rq,
                            rank_p=rq - d[F.p], defect={str(l): v for l, v in d.items() if v})
    out["secs"] = round(time.time() - t0, 1)
    print(json.dumps(out), flush=True)
    return out


res = []
if mode == "small":
    F9, F27 = GF(3, 2), GF(3, 3)
    sm = list(primerange(2, 50))
    res.append(analyse("q9 Baer subplane", F9, K.baer9(F9), sm))
    res.append(analyse("q9 Hermitian unital", F9, K.unital9(F9), sm))
    res.append(analyse("q27 two-graph + ideal pt", F27, K.twograph(F27), sm))
    res.append(analyse("KSzT 19-pt F_11 (not blocking)", GF(11), KSZT, sm))
    for f, p in [("q7_cap4.txt", 7), ("q11_cap4.txt", 11), ("q13_cap5.txt", 13), ("q17_cap5.txt", 17), ("q19_cap5.txt", 19)]:
        res.append(analyse(f"p{p} {f}", GF(p), read_triples(N("2026-12-12_wave32_mobius_helfgott", "data", f), p), sm))
    D = N("2026-12-10_wave16_nearcube_ratio_cap5data", "W16-cap5data", "wit")
    for f in sorted(os.listdir(D)):
        p = int(f.split("_")[1])
        res.append(analyse("W16 " + f, GF(p), read_triples(os.path.join(D, f), p), sm))
else:
    jobs = [(N("2026-12-11_sweep_p41_151", "witnesses", "p41_K5.txt"), 41),
            (N("2026-12-12_wave32_mobius_helfgott", "data", "PG2_47_cap6_129pts.txt"), 47)]
    WD = N("2026-12-11_sweep_p41_151", "witnesses")
    jobs += sorted([(os.path.join(WD, f), int(f[1:].split("_")[0])) for f in os.listdir(WD) if "K7" in f], key=lambda x: x[1])
    KD = N("2026-12-12_wave24_kcensus", "witnesses")
    jobs += sorted([(os.path.join(KD, f), int(f[1:].split("_")[0])) for f in os.listdir(KD) if "K8" in f], key=lambda x: x[1])
    if len(sys.argv) > 2:
        jobs = [j for j in jobs if j[1] <= int(sys.argv[2])]
    for path, p in jobs:
        ells = [2, 3, 5, int(prevprime(p)), p, int(nextprime(p))]
        res.append(analyse(os.path.basename(path), GF(p), read_triples(path, p), ells))
json.dump(res, open(os.path.join(HERE, "..", "out", f"witnesses_{mode}.json"), "w"), indent=1)
