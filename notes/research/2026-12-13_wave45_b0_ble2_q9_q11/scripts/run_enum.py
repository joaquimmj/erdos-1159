"""Driver for enum2.c.  usage: run_enum.py q C shape(B0|Ble2) v [outfile]
Fixes column 0 = {0,1} and column 1 = {0,v} (v = element code).  Prints #affine sets, #models (A, I).
Models are expanded (all valid I) and written to outfile as JSON lines {"cols": [...], "I": [...]}."""
import itertools, json, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from gf import tables_text

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(os.environ.get("SCRATCH", HERE), "enum2")


def build():
    src = os.path.join(HERE, "enum2.c")
    if not os.path.exists(BIN) or os.path.getmtime(BIN) < os.path.getmtime(src):
        subprocess.check_call(["gcc", "-O2", "-o", BIN, src])


def expand(line, q, C, shape):
    left, right = line[1:].split("|")
    cols = list(map(int, left.split()))
    forced, free, used = map(int, right.split())
    fl = [m for m in range(q) if free >> m & 1]
    fs = [m for m in range(q) if forced >> m & 1]
    out = []
    for r in range(len(fl) + 1):
        for extra in itertools.combinations(fl, r):
            I = sorted(fs + list(extra))
            k = len(I)
            if shape == 0 and not (1 <= k <= C):
                continue
            if shape == 1 and not (2 <= k <= C and used + k - 2 <= 2):
                continue
            out.append({"cols": cols, "I": I})
    return out


def run(q, C, shape, v, outfile=None):
    build()
    inp = tables_text(q, C, shape, 0b11, (1 << 0) | (1 << v))
    t = time.time()
    p = subprocess.run(["nice", "-n", "19", BIN], input=inp, capture_output=True, text=True, check=True)
    dt = time.time() - t
    lines = [l for l in p.stdout.splitlines() if l.startswith("A")]
    models = [m for l in lines for m in expand(l, q, C, shape)]
    if outfile:
        with open(outfile, "w") as f:
            for m in models:
                f.write(json.dumps(m) + "\n")
    return len(lines), len(models), dt, p.stderr.strip()


if __name__ == "__main__":
    q, C = int(sys.argv[1]), int(sys.argv[2])
    shape = {"B0": 0, "Ble2": 1}[sys.argv[3]]
    v = int(sys.argv[4])
    out = sys.argv[5] if len(sys.argv) > 5 else None
    na, nm, dt, err = run(q, C, shape, v, out)
    print(f"q={q} C={C} shape={sys.argv[3]} v={v} affine={na} models={nm} time={dt:.1f}s  [{err}]")
