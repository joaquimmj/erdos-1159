#!/usr/bin/env python3
"""sym_vs_size.py — |Stab_PGL(S)| and best non-automorphism overlap for many local-search sets at the
threshold C = c(q): q = 9 (C = 4, own ls.c runs), p = 11 (C = 4, own), p = 13 (C = 5, W16 raw, n <= 30),
p = 17, 19 (C = 5, W16 raw, smallest sizes).  Output: out/sym_vs_size.jsonl"""
import glob, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = "out/sym_vs_size.jsonl"
done = set(json.loads(l)["set"] for l in open(OUT)) if os.path.exists(OUT) else set()
sets = []
os.makedirs("data/ls_extra", exist_ok=True)
for q, C, s0, seeds, steps in ((9, 4, 20, range(101, 131), 3000000), (11, 4, 21, range(101, 113), 2000000)):
    for s in seeds:
        out = "data/ls_extra/ls_q%d_C%d_s%d.txt" % (q, C, s)
        if not os.path.exists(out) and not os.path.exists(out + ".fail"):
            r = subprocess.run(["scripts/ls", "data/T%d.in" % q, str(C), str(s0), str(steps), str(s), out], capture_output=True, text=True).stdout
            if not r.startswith("FOUND"): open(out + ".fail", "w").write(r)
        if os.path.exists(out): sets.append(out)
W = "../2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/raw/"
for f in sorted(glob.glob(W + "ls_p13_s*_k*.txt")):
    if int(f.split("_s")[1].split("_")[0]) <= 30: sets.append(f)
for p, mx in ((17, 36), (19, 36)):
    for f in sorted(glob.glob(W + "ls_p%d_s*_k*.txt" % p)):
        if int(f.split("_s")[1].split("_")[0]) <= mx: sets.append(f)
for f in sets:
    if f in done: continue
    q, C, S = geom.load_set(f); F = geom.Field(q); L = geom.loads(F, S)
    inp = "data/tmp/" + os.path.basename(f) + ".in"; geom.write_cinput(F, S, inp)
    o = subprocess.run(["scripts/sigma", inp, "2", "1"], capture_output=True, text=True).stdout.split("\n")
    b = o[1].split(); h = [int(x.split(":")[0]) for x in o[2].split()[1:]]
    nonaut = [x for x in h if x < len(S)]
    d = dict(set=f, q=q, n=len(S), cap=int(L.max()), stab=int(b[7]) + 1, best_nonaut=max(nonaut) if nonaut else 0,
             certified_gt=int(o[0].split()[9]))
    open(OUT, "a").write(json.dumps(d) + "\n"); print(d, flush=True)
