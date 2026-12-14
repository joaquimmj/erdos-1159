"""Cube-and-conquer for B0 at p = 11 (C = 4) with CaDiCaL --lrat and lrat-check.
usage: run_lrat_cubes.py BINDIR WORKDIR OUT.jsonl [ncpu] [timeout] [PRIOR.jsonl] [cube,cube,...]
(W51: copied from W48 with two optional arguments: PRIOR.jsonl = records of subcubes already done (W48's
data/lrat_cubes.jsonl; only UNSAT + VERIFIED records count as done), and a comma list of cube indices to run.)
For each of the 12 Lemma-P cubes (data/p11_B0_cubes.txt) the first non-fixed column s (s = 3 if the third
fixed column is 2, else s = 2) is split into its 55 possible point pairs {y1, y2} (B0: exactly 2 points per
column, so the 55 subcubes cover the cube).  Each subcube CNF = gencnf.py encoding (W45, sequential counters)
plus unit clauses for column s.  CaDiCaL 3.1.0 writes a text LRAT proof to WORKDIR, lrat-check checks it,
the proof's sha256 is recorded and the proof is deleted.  WORKDIR must be outside the repository."""
import hashlib, itertools, json, multiprocessing as mp, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gencnf import build, parse_fixed

Q, C = 11, 4


def sha(fn):
    h = hashlib.sha256()
    with open(fn, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


_cache = {}


def cnf_text(cube, s, pair):
    """identical (byte for byte) to building the CNF of cube + [s:pair] with gencnf.build: the fixed-column
    units are the last clauses, so the base clauses are cached and the 11 units of column s appended."""
    key = tuple(cube)
    if key not in _cache:
        cnf = build(Q, C, "B0", parse_fixed(list(cube)))
        _cache[key] = (cnf.nv, [" ".join(map(str, c)) + " 0" for c in cnf.clauses])
    nv, base = _cache[key]
    units = [f"{1 + s * Q + y} 0" if y in pair else f"{-(1 + s * Q + y)} 0" for y in range(Q)]
    return "\n".join([f"p cnf {nv} {len(base) + Q}"] + base + units) + "\n"


def task(args):
    bindir, work, ci, cube, s, pair, tlim = args
    base = os.path.join(work, f"c{ci:02d}_{pair[0]}_{pair[1]}")
    with open(base + ".cnf", "w") as f:
        f.write(cnf_text(cube, s, pair))
    rec = {"cube": ci, "fixed": cube, "split_col": s, "pair": list(pair), "cnf_sha256": sha(base + ".cnf")}
    t0 = time.time()
    p = subprocess.run(["nice", "-n", "19", os.path.join(bindir, "cadical"), "-q", "-t", str(tlim), "--lrat=true",
                        "--binary=false", base + ".cnf", base + ".lrat"], capture_output=True, text=True)
    rec["solve_s"] = round(time.time() - t0, 2)
    rec["rc"] = p.returncode
    if p.returncode == 20:
        rec["lrat_bytes"] = os.path.getsize(base + ".lrat")
        rec["lrat_sha256"] = sha(base + ".lrat")
        with open(base + ".lrat") as f:   # an addition line "id 0 hints 0" derives the empty clause
            rec["empty_clause_line"] = any(len(t) > 2 and t[1] == "0" and t[0] != "d" for t in map(str.split, f))
        t0 = time.time()
        o = subprocess.run(["nice", "-n", "19", os.path.join(bindir, "lrat-check"), base + ".cnf", base + ".lrat"],
                           capture_output=True, text=True).stdout
        rec["check_s"] = round(time.time() - t0, 2)
        ok = any(l.strip() in ("c VERIFIED", "s VERIFIED") for l in o.splitlines()) and "NOT" not in o and rec["empty_clause_line"]
        rec["lrat_check"] = "VERIFIED" if ok else "FAIL: " + " | ".join(o.strip().splitlines())[:160]
    elif p.returncode == 10:
        rec["model"] = [int(t) for l in p.stdout.splitlines() if l.startswith("v") for t in l.split()[1:]]
    for ext in (".lrat", ".cnf"):
        if os.path.exists(base + ext) and not (p.returncode == 10 and ext == ".cnf"):
            os.remove(base + ext)
    return rec


def main():
    bindir, work, out = sys.argv[1], sys.argv[2], sys.argv[3]
    ncpu = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    tlim = int(sys.argv[5]) if len(sys.argv) > 5 else 600
    cubes = [l.split() for l in open(os.path.join(HERE, "..", "data", "p11_B0_cubes.txt"))
             if l.strip() and not l.startswith("#")]
    prior = sys.argv[6] if len(sys.argv) > 6 else None
    only = {int(t) for t in sys.argv[7].split(",")} if len(sys.argv) > 7 else set(range(len(cubes)))
    done = set()
    for fn in (out, prior):
        if fn and os.path.exists(fn):
            for l in open(fn):
                r = json.loads(l)
                if fn == out or (r["rc"] == 20 and r.get("lrat_check") == "VERIFIED"):
                    done.add((r["cube"], tuple(r["pair"])))
    tasks = []
    for ci, cube in enumerate(cubes):
        if ci not in only:
            continue
        fixedcols = {int(t.split(":")[0]) for t in cube}
        s = min(x for x in range(Q) if x not in fixedcols)
        for pair in itertools.combinations(range(Q), 2):
            if (ci, pair) not in done:
                tasks.append((bindir, work, ci, cube, s, pair, tlim))
    with mp.Pool(ncpu) as pool, open(out, "a") as f:
        for rec in pool.imap_unordered(task, tasks):
            f.write(json.dumps(rec) + "\n")
            f.flush()


if __name__ == "__main__":
    main()
