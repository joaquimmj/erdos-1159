#!/usr/bin/env python3
"""Case 6-27, t4 = 39 of PG(2,13): solve the double-lex selector cubes (i, j) (NOTE_split.md 3.6, 6) with CaDiCaL
+ DRAT, check with drat-trim, print ONE result line per cube.
usage: cube39.py CHUNK CHUNKS [WORKDIR]   (cube number n = 0..3345 in (i, j) order; this chunk does n = CHUNK mod CHUNKS)
env: TOOLS (dir with cadical, kissat, drat-trim), TO_SOLVE (s, default 3000), TO_CHECK (s, default 6000), LIMIT (max cubes)"""
import os, sys, subprocess, hashlib, time
from gentomo import build, dump, P13
from mk39L import R, C, ORB, KEY, T1, p
chunk, chunks = int(sys.argv[1]), int(sys.argv[2])
W = sys.argv[3] if len(sys.argv) > 3 else "out"; os.makedirs(W, exist_ok=True)
T = os.environ["TOOLS"]; tos = int(os.environ.get("TO_SOLVE", 3000)); toc = int(os.environ.get("TO_CHECK", 6000))
lim = int(os.environ.get("LIMIT", 10**9))
cubes = [(i, j) for i in range(85) for j in range(len(T1(i)))]
assert len(cubes) == 3346
sha = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
done = 0
for n in range(chunk, len(cubes), chunks):
    if done >= lim: break
    done += 1
    i, j = cubes[n]; v1 = T1(i)[j]
    sel = {m: [v for v in C if ORB[v] >= i and KEY[v] >= KEY[v1]] for m in range(2, p)}
    cnf = build(**P13, cfg={0: list(R[i]), 1: list(v1)}, powers=11, selv=sel)
    f = f"{W}/q{i}_{j}"
    with open(f + ".cnf", "w") as fh:
        dump(cnf, fh, f"PG(2,13) 6-27 t4=39 cube i={i} j={j} (= mk39L.py {i} {j} --pow 11 --sel) slope0={R[i]} slope1={v1}")
    t0 = time.time()
    r = subprocess.run(["timeout", str(tos), f"{T}/cadical", "-q", "--no-binary", f + ".cnf", f + ".drat"],
                       capture_output=True, text=True).stdout
    t1 = time.time()
    st = "UNSAT" if "s UNSATISFIABLE" in r else "SAT" if "s SATISFIABLE" in r else "UNKNOWN"
    dl = "none"
    if st == "UNSAT":
        o = subprocess.run(["timeout", str(toc + 60), f"{T}/drat-trim", f + ".cnf", f + ".drat", "-t", str(toc)],
                           capture_output=True, text=True).stdout.replace("\r", "")
        dl = next((l for l in o.splitlines() if l.startswith("s ")), "none")
    t2 = time.time()
    psz = os.path.getsize(f + ".drat") if os.path.exists(f + ".drat") else 0
    print(f"RESULT 6-27 t4=39 cube {n} i={i} j={j} {st} cadical={t1-t0:.1f}s drat-trim={t2-t1:.1f}s [{dl}] "
          f"cnf_sha256={sha(f + '.cnf')} proof_sha256={sha(f + '.drat') if psz else '-'} proof_bytes={psz}", flush=True)
    if st == "SAT":    # never expected: keep the model lines for verification
        print("MODEL", n, " ".join(l for l in r.splitlines() if l.startswith("v")).replace("\n", " "), flush=True)
    for e in (".cnf", ".drat"):
        if os.path.exists(f + e): os.remove(f + e)
