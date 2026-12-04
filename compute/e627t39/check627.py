#!/usr/bin/env python3
"""Acceptance check of case 6-27, t4 = 39 (ENCODING.md 17.6, 18): for every cube n = 0..3345 rebuild the CNF exactly as
cube39.py writes it (comment line included), hash it, and compare with the sha256_cnf column of
results/q13_627/6-27-t39.tsv; also check that each row is UNSAT with 's VERIFIED' and that the table's (n, i, j) list
equals the cube list of cube39.py.
usage (from anywhere): python3 check627.py CHUNK CHUNKS     (this chunk checks n = CHUNK mod CHUNKS)
env: ONLY=n1,n2,... (check only these cubes; local sampling), TABLE (default: <repo>/results/q13_627/6-27-t39.tsv)
Output: one 'CHECK n i j OK|MISMATCH ...' line per cube and one 'SUMMARY ...' line. The case is accepted iff every
chunk prints 'SUMMARY ... mismatch=0 ... table=OK sources=OK' and the checked counts over all chunks sum to 3346."""
import os, sys, hashlib, time
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
from gentomo import build, dump, P13
from mk39L import R, C, ORB, KEY, T1, p

# the files whose code the rebuild below reproduces (as of commit fa66fa3, which produced the table)
PIN = {"cube39.py": "d6b1a645087b243312c10301b17c7ce02cd96ca0a992f547665d1275d7925e49",
       "gentomo.py": "77a135ce25f8c883105b5aa3c0adbbb6cd0515f527103ac7b9d1bfc7f1115ce4",
       "mk39L.py": "29761e4ab4ba0a5ddf9908b14d8b62e21a5c8e4413c88a32e23497236ea2e562",
       "orbits.py": "db9de121f1919e4157ab3ccd21933e6d4606b34a6cef58ba210d652ab1f9a89e",
       "gen_cube.py": "df71d9b2c88e2ca0242406fbe67753628e9a18a0e984b66fe6c3ec6225e13ccc"}
src_ok = all(hashlib.sha256(open(f"{D}/{f}", "rb").read()).hexdigest() == h for f, h in PIN.items())

class Sha:   # file-like sink: hash what dump() writes instead of storing up to ~100 MB per CNF
    def __init__(self): self.h = hashlib.sha256()
    def write(self, s): self.h.update(s.encode())

def cnf_sha(i, j):   # lines copied from cube39.py (same arguments, same comment)
    v1 = T1(i)[j]
    sel = {m: [v for v in C if ORB[v] >= i and KEY[v] >= KEY[v1]] for m in range(2, p)}
    cnf = build(**P13, cfg={0: list(R[i]), 1: list(v1)}, powers=11, selv=sel)
    fh = Sha()
    dump(cnf, fh, f"PG(2,13) 6-27 t4=39 cube i={i} j={j} (= mk39L.py {i} {j} --pow 11 --sel) slope0={R[i]} slope1={v1}")
    return fh.h.hexdigest(), len(cnf.cl)

chunk, chunks = int(sys.argv[1]), int(sys.argv[2])
cubes = [(i, j) for i in range(85) for j in range(len(T1(i)))]   # cube39.py's enumeration
table = os.environ.get("TABLE", f"{D}/../../results/q13_627/6-27-t39.tsv")
rows = [l.rstrip("\n").split("\t") for l in open(table)]
hdr, rows = rows[0], rows[1:]
col = {k: hdr.index(k) for k in ("cube", "i", "j", "verdict", "drat_trim", "sha256_cnf")}
tab_ok = (len(cubes) == 3346 and len(rows) == 3346 and
          [(int(r[col["cube"]]), int(r[col["i"]]), int(r[col["j"]])) for r in rows] == [(n, i, j) for n, (i, j) in enumerate(cubes)])
print(f"HEADER chk627 chunk {chunk}/{chunks} cubes={len(cubes)} rows={len(rows)} table={'OK' if tab_ok else 'MISMATCH'} "
      f"sources={'OK' if src_ok else 'MISMATCH'} table_sha256={hashlib.sha256(open(table, 'rb').read()).hexdigest()}", flush=True)

todo = [int(x) for x in os.environ["ONLY"].split(",")] if os.environ.get("ONLY") else range(len(cubes))
ok = bad = 0; t_all = time.time()
for n in todo:
    if n % chunks != chunk: continue
    i, j = cubes[n]; r = rows[n] if n < len(rows) else [""] * len(hdr)
    t0 = time.time(); h, ncl = cnf_sha(i, j); dt = time.time() - t0
    why = [w for w, bad_ in (("row", (r[col["cube"]], r[col["i"]], r[col["j"]]) != (str(n), str(i), str(j))),
                             ("verdict", r[col["verdict"]] != "UNSAT"), ("drat", r[col["drat_trim"]] != "s VERIFIED"),
                             ("sha", r[col["sha256_cnf"]] != h)) if bad_]
    ok += not why; bad += bool(why)
    print(f"CHECK {n} i={i} j={j} {'OK' if not why else 'MISMATCH ' + ','.join(why)} clauses={ncl} build={dt:.1f}s "
          f"cnf_sha256={h}", flush=True)
print(f"SUMMARY chk627 chunk {chunk}/{chunks} checked={ok + bad} ok={ok} mismatch={bad} table={'OK' if tab_ok else 'MISMATCH'} "
      f"sources={'OK' if src_ok else 'MISMATCH'} time={time.time() - t_all:.0f}s", flush=True)
