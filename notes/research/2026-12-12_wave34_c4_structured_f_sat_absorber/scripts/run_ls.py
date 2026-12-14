"""Driver: build the instance for (q, f, C), run ls_fixedf, verify any solution independently.
usage: python3 run_ls.py q FNAME C seconds seed [fseed] [--out FILE] [--keep]
FNAME as in fixedf.py; 'none' = unrestricted baseline (no fixed points, no column constraint).
Prints one JSON line (with g and I for fixed-f solutions)."""
import sys, os, json, subprocess, tempfile
from fixedf import field, plane, make_f, graph_loads, verify

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    out = None
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
        a.remove(out)
    q, name, C, secs, seed = int(a[0]), a[1], int(a[2]), float(a[3]), int(a[4])
    fseed = int(a[5]) if len(a) > 5 else 1
    F = field(q)
    L = plane(F)
    N = q * q + q + 1
    f = None if name == "none" else make_f(F, name, fseed)
    fixed = set(x * q + f[x] for x in range(q)) if f is not None else set()
    col = [(i // q if (f is not None and i < q * q) else -1) for i in range(N)]
    rec = {"q": q, "f": name, "C": C, "seed": seed, "fseed": fseed, "secs": secs}
    if f is not None:
        ga = graph_loads(F, f, L)
        rec["cap_f"] = max(ga)
        rec["missing_lines"] = sum(1 for v in ga if v == 0)
        if max(ga) > C:
            rec["res"] = "TRIVIAL_UNSAT"
            print(json.dumps(rec))
            return
    fd, path = tempfile.mkstemp(suffix=".inst", dir=HERE)
    with os.fdopen(fd, "w") as fh:
        fh.write(f"{N} {len(L)} {C}\n")
        for ln in L:
            fh.write(str(len(ln)) + " " + " ".join(map(str, ln)) + "\n")
        fh.write(" ".join("1" if i in fixed else "0" for i in range(N)) + "\n")
        fh.write(" ".join(map(str, col)) + "\n")
    try:
        res = subprocess.run([os.path.join(HERE, "ls_fixedf"), path, str(secs), str(seed)],
                             capture_output=True, text=True).stdout
    finally:
        os.remove(path)
    first = res.splitlines()[0]
    kv = dict(t.split("=") for t in first.split()[1:])
    rec.update({k: float(v) for k, v in kv.items()})
    if first.startswith("SOLVED"):
        S = [int(t) for t in res.splitlines()[1].split()[1:]]
        ok, ld = verify(F, S, C)
        assert ok, "verification failed"
        if f is not None:
            cols = [i // q for i in S if i < q * q and i not in fixed]
            assert len(cols) == len(set(cols)), "column constraint violated"
        rec["res"] = "SOLVED"
        rec["size"] = len(S)
        hist = {}
        for v in ld:
            hist[v] = hist.get(v, 0) + 1
        rec["hist"] = dict(sorted(hist.items()))
        if f is not None:
            rec["g"] = {str(i // q): i % q for i in S if i < q * q and i not in fixed}
            rec["I"] = [i - q * q for i in S if i >= q * q]
            rec["f_vals"] = f
        rec["S"] = S
    else:
        rec["res"] = "FAIL"
    if out:
        with open(out, "a") as fh:
            fh.write(json.dumps(rec) + "\n")
    for k in ("S", "f_vals", "g"):
        rec.pop(k, None)
    print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
