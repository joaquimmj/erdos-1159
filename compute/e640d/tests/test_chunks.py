#!/usr/bin/env python3
"""The depth-0 split (chunk, chunks) of tomod and tomo2d is a partition: on random AG(2,5)/AG(2,7) instances the
union of the SOL lines over chunks equals the unsplit output, with no repeats."""
import random, subprocess, os, collections
from test_tomod import vec, prof
D = os.path.dirname(os.path.abspath(__file__))
random.seed(4); ok = bad = 0
for trial in range(12):
    p = random.choice([5, 7]); N = random.randint(5, 2 * p)
    A0 = set(random.sample([(a, b) for a in range(p) for b in range(p)], N))
    ncol = [sum(1 for b in range(p) if (a, b) in A0) for a in range(p)]
    pl = sorted({prof(vec(A0, p, m)) for m in range(p) if max(vec(A0, p, m)) <= 4})
    if not pl or any(max(vec(A0, p, m)) > 4 for m in range(p)): continue
    inp = f"{p} {N}\n{' '.join(map(str, ncol))}\n{random.randrange(p)}\n" + "".join(f"{len(pl)}\n" + "".join(" ".join(map(str, q)) + "\n" for q in pl) for _ in range(p))
    for b in ("tomod", "tomo2d"):
        run = lambda *a: [l for l in subprocess.run([f"{D}/../{b}", "1000000", *a], input=inp, capture_output=True, text=True, timeout=600).stdout.splitlines() if l.startswith("SOL")]
        full = run(); parts = []
        for c in range(3): parts += run(str(c), "3")
        r = collections.Counter(parts) == collections.Counter(full) and len(set(full)) == len(full)
        ok += r; bad += not r
        print(b, p, N, len(full), len(parts), "OK" if r else "FAIL", flush=True)
print("passed", ok, "failed", bad)
