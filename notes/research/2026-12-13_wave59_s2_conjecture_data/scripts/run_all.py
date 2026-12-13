#!/usr/bin/env python3
"""run_all.py — W59-S2-data batch: corpus construction + tests (sigma, pencil, conic, subplane).
Run from the memo directory:  nice -n 19 python3 scripts/run_all.py [stage]
Results: out/results.jsonl (one JSON object per (set, test)); resumable.
Paths are relative to the memo directory; repo witness files are read via ../<dir>.
"""
import glob, json, os, random, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geom

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(HERE)
RES = "../"                       # notes/research
ROOT = "../../../"                # repo root
OUT = "out/results.jsonl"
SC = "scripts/"
TMP = "data/tmp"; os.makedirs(TMP, exist_ok=True); os.makedirs("data/ls", exist_ok=True); os.makedirs("data/ctrl", exist_ok=True)

def done_keys():
    k = set()
    if os.path.exists(OUT):
        for l in open(OUT):
            d = json.loads(l); k.add((d["set"], d["test"]))
    return k

def emit(d):
    with open(OUT, "a") as f: f.write(json.dumps(d) + "\n")

def run(cmd, timeout=900):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return r.stdout

# ---------------------------------------------------------------- corpus
def gen_ls():
    plan = [(9, 4, 20, range(1, 9), 3000000), (11, 4, 21, range(1, 5), 2000000), (11, 5, 24, range(1, 3), 2000000)]
    plan += [(p, 5, int(2.2 * p), range(1, 3), 2000000) for p in (23, 29, 31, 37, 41, 43)]
    plan += [(p, 6, int(2.5 * p), range(1, 3), 2000000) for p in (23, 29, 31, 37, 41, 43, 47, 53)]
    plan += [(p, 7, int(2.8 * p), range(1, 3), 1500000) for p in (41, 47, 53, 59, 61, 67, 71, 73, 79)]
    plan += [(p, 8, int(3.0 * p), range(1, 2), 1000000) for p in (79, 83, 89)]
    log = open("out/ls_log.txt", "a")
    for q, C, s0, seeds, steps in plan:
        for s in seeds:
            out = "data/ls/ls_q%d_C%d_s%d.txt" % (q, C, s)
            if os.path.exists(out) or os.path.exists(out + ".fail"): continue
            r = run([SC + "ls", "data/T%d.in" % q, str(C), str(s0), str(steps), str(s), out])
            log.write(r); log.flush()
            if not r.startswith("FOUND"): open(out + ".fail", "w").write(r)

def ctrl_for(q, n, seed):
    out = "data/ctrl/unif_q%d_n%d_s%d.txt" % (q, n, seed)
    if not os.path.exists(out):
        F = geom.Field(q); pts = geom.all_points(F); rng = random.Random(1000 * q + 7 * n + seed)
        S = rng.sample(pts, n)
        with open(out, "w") as f:
            f.write("# PG(2,%d) uniform random control, size %d, seed %d\n" % (q, n, seed))
            for P in S: f.write("%d %d %d\n" % P)
    return out

def pick_w16(p, sizes):
    fs = []
    for s in sizes:
        c = sorted(glob.glob(RES + "2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/raw/ls_p%d_s%d_k1.txt" % (p, s)))
        if c: fs.append(c[0])
    return fs

def corpus():
    C = []
    add = lambda f, cat: C.append((f, cat))
    for f in sorted(glob.glob("data/ls/*.txt")): add(f, "own_ls")
    for f in pick_w16(13, (21, 24, 27, 30, 33, 36, 40, 45)) + pick_w16(17, (33, 36, 40, 44, 48)) + pick_w16(19, (33, 37, 41, 45)):
        add(f, "w16_ls")
    for f in ("results/q7_cap4.txt", "results/q11_cap4.txt", "results/q13_cap5.txt", "results/q17_cap5.txt", "results/q19_cap5.txt"):
        add(ROOT + f, "named")
    nd = RES + "2026-12-12_wave25_nondesarguesian/witnesses/"
    for f in ("PG9_c4", "PG16_c4", "PG25_c5", "PG27_c4"): add(nd + f + ".txt", "pp_stored")
    for f in sorted(glob.glob(RES + "2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/rawg/g_p23_*_0.txt"))[:4]: add(f, "sym")
    for f in sorted(glob.glob(RES + "2026-12-11_sweep_p41_151/witnesses/p*_K*.txt")):
        p = int(os.path.basename(f).split("_")[0][1:])
        if p <= 83: add(f, "sym")
    for f in sorted(glob.glob(RES + "2026-12-13_wave47_cap6_p59_target/witnesses/p*.txt")): add(f, "sym")
    add(ROOT + "drafts/barriers_note/witnesses/PG2_23_cap5_56pts.txt", "sym")
    for f in sorted(glob.glob(RES + "2026-12-13_wave52_asymmetric_witnesses/witnesses/p*_f1_*.txt")):
        p = int(os.path.basename(f).split("_")[0][1:])
        if p <= 73: add(f, "asym_w52")
    return C

# ---------------------------------------------------------------- tests
CTRLCAP = {}

def main(stage):
    if stage in ("all", "ls"): gen_ls()
    if stage == "ls": return
    keys = done_keys()
    items = corpus()
    # controls: one uniform random set per (q, n) of each own_ls / w16 / pp set, and per asym set
    ctrl = []
    for f, cat in items:
        if cat in ("own_ls", "w16_ls", "pp_stored", "asym_w52", "named"):
            q, Cc, S = geom.load_set(f)
            L0 = geom.loads(geom.Field(q), S)
            cf = ctrl_for(q, len(S), 1); ctrl.append((cf, "ctrl_unif")); CTRLCAP[os.path.relpath(cf, HERE)] = int(L0.max())
    items += ctrl
    for f, cat in items:
        q, Cc, S = geom.load_set(f); n = len(S)
        F = geom.Field(q); L = geom.loads(F, S); cap = int(L.max()); mn = int(L.min())
        name = os.path.relpath(f, HERE)
        inp = TMP + "/" + os.path.basename(f) + ".in"
        if not os.path.exists(inp): geom.write_cinput(F, S, inp)
        base = dict(set=name, cat=cat, q=q, n=n, minload=mn, maxload=cap, parentcap=CTRLCAP.get(name))
        tests = []
        if q <= 19 or q in (25, 27) and n <= 56: tests.append("sigma")
        if q <= 31: tests.append("conic")
        if q in (9, 16, 25, 27): tests.append("subplane")
        if 11 <= q <= 83: tests.append("pencil")
        for t in tests:
            if (name, t) in keys: continue
            if t == "sigma":
                o = run([SC + "sigma", inp, "4", "1"]).split("\n")
                a = o[0].split(); b = o[1].split()
                d = dict(base, test=t, det_bases=int(a[5]), certified_gt=int(a[9]), maxov=int(b[3]), maxfrac=float(b[5]),
                         n_auto_nonid=int(b[7]), found_ge_half=int(b[1]), hist=o[2])
            elif t == "conic":
                a = run([SC + "conic", inp]).split()
                d = dict(base, test=t, best_nondeg=int(a[7]), count_best=int(a[9]), best_any=int(a[11]))
            elif t == "subplane":
                rows = []
                for q0 in {9: (3,), 16: (4, 2), 25: (5,), 27: (3,)}[q]:
                    a = run([SC + "subplane", inp, str(q0)]).split()
                    rows.append(dict(q0=q0, best=int(a[9]), hist=" ".join(a[11:])))
                d = dict(base, test=t, rows=rows)
            elif t == "pencil":
                Cw = cap if cat != "ctrl_unif" else CTRLCAP.get(name, 7)
                o = run([SC + "pencil", inp, str(max(2 * Cw, 2))]).strip().split("\n")[1:]
                rows = []
                for l in o:
                    a = l.split(); rows.append(dict(P=int(a[1]), D=int(a[3]), Dfrac=float(a[5]), meanfrac=float(a[9]), argV=a[11]))
                d = dict(base, test=t, Pmax=max(2 * Cw, 2), rows=rows)
            emit(d); print(name, t, flush=True)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "all")
