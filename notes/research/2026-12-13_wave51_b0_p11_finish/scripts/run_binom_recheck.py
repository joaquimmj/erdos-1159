"""Independent re-check of one Lemma-P cube: second encoding (gencnf_binom.py: binomial at-most-k, no auxiliary
variables, different variable numbering), different split column, different solver and checker
(kissat 4.0.4 with DRAT, drat-trim).
usage: run_binom_recheck.py BINDIR WORKDIR OUT.jsonl cube_index split_col [ncpu] [y1,y2]
(W51: optional last argument restricts the run to the one subcube {y1, y2} on the split column.)"""
import hashlib, itertools, json, multiprocessing as mp, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gencnf_binom import text, parse_fixed

P, C = 11, 4


def sha(fn):
    h = hashlib.sha256()
    with open(fn, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def task(args):
    bindir, work, ci, cube, s, pair = args
    base = os.path.join(work, f"b{ci:02d}_{pair[0]}_{pair[1]}")
    with open(base + ".cnf", "w") as f:
        f.write(text(P, C, parse_fixed(cube + [f"{s}:{pair[0]},{pair[1]}"])))
    rec = {"cube": ci, "fixed": cube, "split_col": s, "pair": list(pair), "cnf_sha256": sha(base + ".cnf")}
    t0 = time.time()
    p = subprocess.run(["nice", "-n", "19", os.path.join(bindir, "kissat"), "-q", base + ".cnf", base + ".drat"],
                       capture_output=True, text=True)
    rec["solve_s"] = round(time.time() - t0, 2)
    rec["rc"] = p.returncode
    if p.returncode == 20:
        rec["drat_sha256"] = sha(base + ".drat")
        t0 = time.time()
        o = subprocess.run(["nice", "-n", "19", os.path.join(bindir, "drat-trim"), base + ".cnf", base + ".drat"],
                           capture_output=True, text=True).stdout
        rec["check_s"] = round(time.time() - t0, 2)
        rec["drat_check"] = "VERIFIED" if any(l.strip() == "s VERIFIED" for l in o.splitlines()) else "FAIL"
    elif p.returncode == 10:
        rec["model"] = [int(t) for l in p.stdout.splitlines() if l.startswith("v") for t in l.split()[1:]]
    for ext in (".drat", ".cnf"):
        if os.path.exists(base + ext):
            os.remove(base + ext)
    return rec


def main():
    bindir, work, out, ci, s = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
    ncpu = int(sys.argv[6]) if len(sys.argv) > 6 else 2
    cubes = [l.split() for l in open(os.path.join(HERE, "..", "data", "p11_B0_cubes.txt"))
             if l.strip() and not l.startswith("#")]
    cube = cubes[ci]
    assert s not in {int(t.split(":")[0]) for t in cube}
    pairs = list(itertools.combinations(range(P), 2))
    if len(sys.argv) > 7:
        pairs = [tuple(int(t) for t in sys.argv[7].split(","))]
    tasks = [(bindir, work, ci, cube, s, pair) for pair in pairs]
    with mp.Pool(ncpu) as pool, open(out, "a") as f:
        for rec in pool.imap_unordered(task, tasks):
            f.write(json.dumps(rec) + "\n")
            f.flush()


if __name__ == "__main__":
    main()
