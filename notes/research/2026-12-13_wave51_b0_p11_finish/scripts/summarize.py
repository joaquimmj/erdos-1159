"""Summarise data/lrat_cubes.jsonl and data/binom_recheck_cube0.jsonl; checks that every cube is covered by
its 55 subcubes (all 2-subsets of F_11 on the split column, the split column not fixed by the cube) and that
every subcube is UNSAT with a verified proof.  usage: summarize.py [datadir]"""
import hashlib, itertools, json, os, sys
from collections import defaultdict
D = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
cubes = [l.split() for l in open(os.path.join(D, "p11_B0_cubes.txt")) if l.strip() and not l.startswith("#")]
allpairs = set(itertools.combinations(range(11), 2))


def report(fn, key):
    if not os.path.exists(os.path.join(D, fn)):
        print(fn, "missing"); return
    R = [json.loads(l) for l in open(os.path.join(D, fn))]
    by = defaultdict(list)
    for r in R:
        by[r["cube"]].append(r)
    tot_s = sum(r["solve_s"] for r in R); tot_c = sum(r.get("check_s", 0) for r in R)
    print(f"{fn}: {len(R)} subcube runs, solve {tot_s/60:.1f} min, check {tot_c/60:.1f} min, "
          f"max solve {max(r['solve_s'] for r in R):.1f} s")
    for ci in sorted(by):
        rs = by[ci]
        s = {r["split_col"] for r in rs}
        pairs = {tuple(r["pair"]) for r in rs}
        assert len(s) == 1 and rs[0]["fixed"] == cubes[ci]
        s = s.pop()
        assert s not in {int(t.split(":")[0]) for t in cubes[ci]}
        unsat = [r for r in rs if r["rc"] == 20 and r.get(key) == "VERIFIED"]
        sat = [r for r in rs if r["rc"] == 10]
        other = [r for r in rs if r not in unsat and r not in sat]
        agg = hashlib.sha256("".join(sorted(r.get("lrat_sha256", r.get("drat_sha256", "")) for r in unsat)).encode()).hexdigest()
        print(f"  cube {ci:2d} {' '.join(cubes[ci]):22s} split col {s:2d}: {len(pairs):2d}/55 pairs"
              f"{' COMPLETE' if pairs == allpairs else ''}, UNSAT+{key} {len(unsat)}, SAT {len(sat)}, other {len(other)}, "
              f"solve {sum(r['solve_s'] for r in rs):6.1f} s, max {max(r['solve_s'] for r in rs):5.1f} s, "
              f"proof bytes {sum(r.get('lrat_bytes', 0) for r in rs)/1e9:.2f} GB, agg sha256 {agg[:16]}")
    done = [ci for ci in by if {tuple(r['pair']) for r in by[ci]} == allpairs and
            all(r["rc"] == 20 and r.get(key) == "VERIFIED" for r in by[ci])]
    print(f"  cubes fully refuted: {len(done)} of {len(cubes)}")


report("lrat_cubes.jsonl", "lrat_check")
report("binom_recheck_cube0.jsonl", "drat_check")
