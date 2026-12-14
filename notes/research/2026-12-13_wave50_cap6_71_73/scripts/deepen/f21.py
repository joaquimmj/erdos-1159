#!/usr/bin/env python3
"""Monomial F21 ansatz (wave-50 deepen, item 3).
G = <diag(w, w^3, 1), (x,y,z)->(y,z,x)>, w of order 7 (p = 1 mod 7), spec dg:7:1:3:cy of ../families.py.
Ansatz: the fundamental triangle (one orbit of size 3) is FORCED in, the non-regular orbits of size 7 (points fixed
by a 3-cycle conjugate) are FORCED out; every regular 21-orbit is free.  Solver: lsfix (copy of compute/lsinv with
FIX/EXCL), one tabu run per seed with a fixed time budget.
usage: f21.py p C seeds(comma) sec outdir [bin] [tmp]
Prints one line per seed: SEED s SOL t=.. size=.. sha=..  /  SEED s NOSOL best=..  and a summary line."""
import os, sys, subprocess, hashlib, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import gfplane, families as FM
p, C = int(sys.argv[1]), int(sys.argv[2])
seeds, sec, outdir = sys.argv[3].split(','), float(sys.argv[4]), sys.argv[5]
BIN = sys.argv[6] if len(sys.argv) > 6 else HERE
TMP = sys.argv[7] if len(sys.argv) > 7 else outdir
assert (p - 1) % 7 == 0
F = gfplane.GF(p)
t0 = time.time()
reps, rows, oid, pts = gfplane.build(F, FM.gens_for(F, 'dg:7:1:3:cy'))
sizes = [r[3] for r in reps]
tri = [o for o in range(len(reps)) if sizes[o] == 3]
seven = [o for o in range(len(reps)) if sizes[o] == 7]
other = sorted(set(sizes) - {3, 7, 21})
assert len(tri) == 1 and not other, (tri, other)
inst = os.path.join(TMP, f'f21_{p}_{os.getpid()}.inst')
gfplane.write_inst(inst, reps, rows, f'F21 p={p}')
print(f'# p={p} C={C} orbits={len(reps)} (3:1, 7:{len(seven)}, 21:{sizes.count(21)}) line-orbits={len(rows)} '
      f'build={time.time() - t0:.1f}s budget={sec}s/seed', flush=True)
env = dict(os.environ, FIX=str(tri[0]), EXCL=','.join(map(str, seven)))
hits, shas = 0, set()
os.makedirs(outdir, exist_ok=True)
for sd in seeds:
    o = subprocess.run([os.path.join(BIN, 'lsfix'), inst, str(C), sd, str(sec), 'ls'], capture_output=True, text=True,
                       env=env).stdout.split('\n')
    tag = o[0].split()[0]
    if tag == 'SOL':
        ch = set(map(int, o[0].split()[1:]))
        assert tri[0] in ch and not (ch & set(seven))
        S = sorted(pts[i] for i in range(len(pts)) if oid[i] in ch)
        body = ''.join('%d %d %d\n' % v for v in S)
        sha = hashlib.sha256(body.encode()).hexdigest()
        fn = os.path.join(outdir, f'q{p}_K{C}_F21_seed{sd}.txt')
        with open(fn, 'w') as f:
            f.write(f'# PG(2,{p}) loads in [1,{C}] |S|={len(S)} F21 ansatz dg:7:1:3:cy seed {sd} '
                    f'(sha256 of the point lines below: {sha})\n' + body)
        hits += 1; shas.add(sha)
        print(f'SEED {sd} SOL {o[1].split("time=")[1]}s size={len(S)} norb={len(ch)} sha={sha[:16]} file={os.path.basename(fn)}', flush=True)
    else:
        print(f'SEED {sd} {o[0]} {o[1]}', flush=True)
os.unlink(inst)
print(f'SUMMARY p={p} C={C} hits={hits}/{len(seeds)} distinct={len(shas)} budget={sec}s', flush=True)
