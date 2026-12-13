#!/usr/bin/env python3
"""Cross-check: point/line orbit counts of gfplane.build (this note) vs compute/lsinv/orbinc.c, for given specs.
usage: orbcheck.py p spec1,spec2,...   (env BIN = directory with orbinc)"""
import os, sys, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gfplane, families as FM
p = int(sys.argv[1]); F = gfplane.GF(p); BIN = os.environ.get('BIN', HERE)
for spec in sys.argv[2].split(','):
    g = FM.gens_for(F, spec)
    reps, rows, _, _ = gfplane.build(F, g)
    fd, gf = tempfile.mkstemp(); os.close(fd); fd, inst = tempfile.mkstemp(); os.close(fd)
    open(gf, 'w').write(f'{len(g)}\n' + ''.join(' '.join(str(x) for r in M for x in r) + '\n' for M in g))
    o = subprocess.run([os.path.join(BIN, 'orbinc'), str(p), gf, '100000', '100000000', inst], capture_output=True, text=True).stdout.split()
    kv = dict(t.split('=') for t in o if '=' in t)
    ok = int(kv['nP']) == len(reps) and int(kv['nL']) == len(rows)
    print(spec, 'mine', len(reps), len(rows), 'orbinc', kv['nP'], kv['nL'], 'OK' if ok else 'MISMATCH')
    os.unlink(gf); os.unlink(inst)
