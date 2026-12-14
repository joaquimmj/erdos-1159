"""Driver for enum3.c.  usage: run_cubes.py q C B0|Ble2 cubefile outprefix
cubefile: one cube per line, "x:y1,y2[,..] x:y1,y2 ..." (fixed columns).  For each cube prints nodes / #affine sets
/ #models; models (expanded over all valid I) are appended to outprefix.jsonl."""
import json, os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(__file__))
from gf import GF
from run_enum import expand

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(os.environ.get("SCRATCH", HERE), "enum3")


def build():
    src = os.path.join(HERE, "enum3.c")
    if not os.path.exists(BIN) or os.path.getmtime(BIN) < os.path.getmtime(src):
        subprocess.check_call(["gcc", "-O2", "-o", BIN, src])


def main():
    q, C, shape = int(sys.argv[1]), int(sys.argv[2]), {"B0": 0, "Ble2": 1}[sys.argv[3]]
    cubes = [l.split() for l in open(sys.argv[4]) if l.strip() and not l.startswith("#")]
    out = open(sys.argv[5] + ".jsonl", "a")
    F = GF(q)
    tab = "\n".join(" ".join(map(str, r)) for r in F.add + F.mul) + "\n"
    build()
    tot = 0
    for cube in cubes:
        fx = []
        for t in cube:
            x, ys = t.split(":")
            fx.append((int(x), sum(1 << int(y) for y in ys.split(","))))
        inp = f"{q} {C} {shape} {len(fx)} " + " ".join(f"{x} {m}" for x, m in fx) + "\n" + tab
        t0 = time.time()
        p = subprocess.run(["nice", "-n", "19", BIN], input=inp, capture_output=True, text=True, check=True)
        lines = [l for l in p.stdout.splitlines() if l.startswith("A")]
        models = [m for l in lines for m in expand(l, q, C, shape)]
        for m in models:
            out.write(json.dumps(m) + "\n")
        tot += len(models)
        print(" ".join(cube), f"affine={len(lines)} models={len(models)} time={time.time()-t0:.1f}s",
              p.stderr.strip(), [l for l in p.stdout.splitlines() if l.startswith("#")], flush=True)
    print("total models", tot)


if __name__ == "__main__":
    main()
