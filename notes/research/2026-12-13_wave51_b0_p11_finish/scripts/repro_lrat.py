"""Re-run selected recorded subcubes from scratch (CNF rebuilt, CaDiCaL --lrat, lrat-check) and compare the CNF
hash and the verdict with the record.  usage: repro_lrat.py BINDIR WORKDIR OUT.jsonl cube:y1,y2 [cube:y1,y2 ...]"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from run_lrat_cubes import task
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
rec = {}
for fn in ("lrat_cubes_w51.jsonl", "lrat_cubes_w51_retry.jsonl"):
    for l in open(os.path.join(D, fn)):
        r = json.loads(l)
        if r["rc"] == 20:
            rec[(r["cube"], tuple(r["pair"]))] = r
bindir, work, out = sys.argv[1:4]
for t in sys.argv[4:]:
    ci, pr = t.split(":"); key = (int(ci), tuple(int(u) for u in pr.split(",")))
    old = rec[key]
    new = task((bindir, work, key[0], old["fixed"], old["split_col"], key[1], 900))
    new["repro_of"] = {"cnf_sha_match": new["cnf_sha256"] == old["cnf_sha256"], "old_solve_s": old["solve_s"],
                       "old_lrat_sha256": old["lrat_sha256"]}
    with open(out, "a") as f:
        f.write(json.dumps(new) + "\n")
