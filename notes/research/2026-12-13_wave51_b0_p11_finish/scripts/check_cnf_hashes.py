"""Integrity check of the recorded CNF hashes: rebuild every subcube CNF of the W51 main run (and the W48 cube-7
records) with run_lrat_cubes.cnf_text and compare its sha256 with the recorded cnf_sha256.  This ties every
recorded UNSAT + LRAT verdict to the cube it claims to refute.  usage (from the memo directory): check_cnf_hashes.py"""
import hashlib, json, os, sys
H = os.path.join(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, H)
from run_lrat_cubes import cnf_text
D = os.path.join(H, "..", "data")
files = [os.path.join(D, "lrat_cubes_w51.jsonl"), os.path.join(D, "lrat_cubes_w51_retry.jsonl"),
         os.path.join(H, "..", "..", "2026-12-13_wave48_b0_p11", "data", "lrat_cubes.jsonl")]
n = bad = 0
for fn in files:
    for l in open(fn):
        r = json.loads(l)
        h = hashlib.sha256(cnf_text(r["fixed"], r["split_col"], tuple(r["pair"])).encode()).hexdigest()
        n += 1
        if h != r["cnf_sha256"]:
            bad += 1
            print("MISMATCH", os.path.basename(fn), r["cube"], r["pair"])
print(f"{n} records, {n - bad} CNF hashes reproduced, {bad} mismatches")
