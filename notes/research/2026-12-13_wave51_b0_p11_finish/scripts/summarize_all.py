"""Combine the W48 records (../2026-12-13_wave48_b0_p11/data/lrat_cubes.jsonl) with the W51 records
(data/lrat_cubes_w51.jsonl, data/lrat_cubes_w51_retry.jsonl) and check that EVERY one of the 12 Lemma-P cubes
is covered by its 55 subcubes (all 2-subsets of F_11 on the split column, a column not fixed by the cube), each
with an UNSAT verdict (rc 20), lrat-check VERIFIED and an empty-clause addition step.  Records that are not
UNSAT+VERIFIED (3 solver runs killed by SIGTERM, rc -15) are listed and ignored; they were re-run in the retry
file.  Also summarises data/binom_recheck_w51.jsonl.  usage (from the memo directory): summarize_all.py"""
import hashlib, itertools, json, os
from collections import defaultdict
H = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
cubes = [l.split() for l in open(os.path.join(H, "data", "p11_B0_cubes.txt")) if l.strip() and not l.startswith("#")]
allpairs = set(itertools.combinations(range(11), 2))
files = [("W48", os.path.join(H, "..", "2026-12-13_wave48_b0_p11", "data", "lrat_cubes.jsonl")),
         ("W51", os.path.join(H, "data", "lrat_cubes_w51.jsonl")),
         ("W51-retry", os.path.join(H, "data", "lrat_cubes_w51_retry.jsonl"))]
good = defaultdict(dict); bad = []; src = defaultdict(lambda: defaultdict(int)); tot = defaultdict(float)
for tag, fn in files:
    for l in open(fn):
        r = json.loads(l)
        tot[tag + " solve_s"] += r["solve_s"]; tot[tag + " check_s"] += r.get("check_s", 0)
        if r["rc"] == 20 and r.get("lrat_check") == "VERIFIED" and r.get("empty_clause_line") is True:
            assert r["fixed"] == cubes[r["cube"]]
            good[r["cube"]][tuple(r["pair"])] = r; src[r["cube"]][tag] += 1
        else:
            bad.append((tag, r["cube"], r["pair"], r["rc"]))
print("runs not counted (not UNSAT+VERIFIED):", bad)
ok = 0
for ci in range(len(cubes)):
    rs = good[ci]
    s = {r["split_col"] for r in rs.values()}
    assert len(s) == 1; s = s.pop()
    assert s not in {int(t.split(":")[0]) for t in cubes[ci]}
    complete = set(rs) == allpairs
    ok += complete
    agg = hashlib.sha256("".join(sorted(r["lrat_sha256"] for r in rs.values())).encode()).hexdigest()
    print(f"cube {ci:2d} {' '.join(cubes[ci]):22s} split col {s}: {len(rs)}/55 {'COMPLETE' if complete else 'INCOMPLETE'}"
          f" solve {sum(r['solve_s'] for r in rs.values()):7.1f} s max {max(r['solve_s'] for r in rs.values()):6.1f} s"
          f" proofs {sum(r['lrat_bytes'] for r in rs.values())/1e9:5.2f} GB agg {agg[:16]}  from {dict(src[ci])}")
print(f"cubes fully refuted (55/55 UNSAT + LRAT VERIFIED + empty clause): {ok} of {len(cubes)}")
for k, v in tot.items():
    print(f"  {k}: {v/60:.1f} min")
fn = os.path.join(H, "data", "binom_recheck_w51.jsonl")
if os.path.exists(fn):
    print("independent re-check (binomial encoding, kissat 4.0.4 + drat-trim):")
    for l in open(fn):
        r = json.loads(l)
        print(f"  cube {r['cube']:2d} col {r['split_col']} pair {r['pair']}: rc {r['rc']} {r.get('drat_check')} "
              f"solve {r['solve_s']} s check {r.get('check_s')} s cnf {r['cnf_sha256'][:16]} drat {r.get('drat_sha256','')[:16]}")
