"""Driver for enum_mom.c.  usage: run_mom.py BIN q C mom(0|1) x:y1,y2 [x:y1,y2 ...]
Prints the enumerator's stderr summary and the number of affine sets / models; writes the affine sets
(lines "A c_0 .. c_{q-1} | forced free") to stdout of the binary, which this driver saves if OUT is set."""
import os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf import GF


def run(binp, q, C, mom, fixed, out=None):
    F = GF(q)
    fx = []
    for t in fixed:
        x, ys = t.split(":")
        fx.append((int(x), sum(1 << int(y) for y in ys.split(","))))
    inp = f"{q} {C} {len(fx)} " + " ".join(f"{x} {m}" for x, m in fx) + "\n"
    inp += "\n".join(" ".join(map(str, r)) for r in F.add + F.mul) + "\n"
    t0 = time.time()
    p = subprocess.run(["nice", "-n", "19", binp, str(mom)], input=inp, capture_output=True, text=True, check=True)
    dt = time.time() - t0
    if out:
        with open(out, "w") as f:
            f.write(p.stdout)
    return p.stderr.strip(), dt, [l for l in p.stdout.splitlines() if l.startswith("A")]


if __name__ == "__main__":
    binp, q, C, mom = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    err, dt, A = run(binp, q, C, mom, sys.argv[5:], os.environ.get("OUT"))
    print(" ".join(sys.argv[5:]), f"time={dt:.1f}s", err, flush=True)
