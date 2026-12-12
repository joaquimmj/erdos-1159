#!/usr/bin/env python3
"""Build the orbit-incidence instance of a group G <= PGL(3,p) for the cap-K blocking-set search.

usage: build_instance.py p spec outfile [maxorb [maxnz]]
  Computes the generators (groups.py, pure Python), then runs the C helper ./orbinc (compiled from orbinc.c by run.sh,
  or here if missing), which computes the point orbits, the line orbits and, for one line of each line orbit, the
  number of points it shares with each point orbit. Specs with more than maxorb (default 20000) point or line orbits,
  or with nL*(p+1) > maxnz (default 1.2e7) incidences to scan, are skipped (printed as SKIP).
  Memory is O(p^2) ints; p = 1000 takes about a second per spec.

Also provides expand(p, spec, reps) -> list of points: the union of the G-orbits of the given representative points
(BFS under the generators, pure Python), used to turn a solution (a list of orbits) back into coordinates.
"""
import os, sys, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import groups

MAXORB = 20000
MAXNZ = 1.2e7


def ensure_binaries():
    for name in ('orbinc', 'lsinv'):
        exe = os.path.join(HERE, name)
        src = exe + '.c'
        if not os.path.exists(exe) or os.path.getmtime(exe) < os.path.getmtime(src):
            subprocess.run(['gcc', '-O2', '-o', exe, src], check=True)


def build(p, spec, outfile, maxorb=MAXORB, maxnz=MAXNZ):
    """returns dict(status='OK'|'SKIP'|'ERR', nP, nL, nz, msg)."""
    ensure_binaries()
    try:
        gens = groups.gens_for(spec, p)
    except (AssertionError, ValueError) as e:
        return dict(status='ERR', msg=f'{spec}: {e}')
    fd, gf = tempfile.mkstemp(suffix='.gens'); os.close(fd)
    with open(gf, 'w') as f:
        f.write(f"{len(gens)}\n")
        for g in gens: f.write(' '.join(str(x) for r in g for x in r) + '\n')
    r = subprocess.run([os.path.join(HERE, 'orbinc'), str(p), gf, str(maxorb), str(int(maxnz)), outfile],
                       capture_output=True, text=True)
    os.unlink(gf)
    line = (r.stdout.strip().splitlines() or [''])[-1]
    if r.returncode != 0:
        return dict(status='ERR', msg=f'orbinc rc={r.returncode} {r.stderr.strip()}')
    kv = dict(t.split('=') for t in line.split()[1:] if '=' in t)
    if line.startswith('SKIP'):
        return dict(status='SKIP', msg=line, nP=int(kv.get('nP', -1)), nL=int(kv.get('nL', -1)))
    return dict(status='OK', msg=line, nP=int(kv['nP']), nL=int(kv['nL']), nz=int(kv['nz']))


def read_reps(instfile):
    """list of (x,y,z,size) of the point orbits, in orbit-id order."""
    with open(instfile) as f:
        ln = f.readline()
        while ln.startswith('c'): ln = f.readline()
        nP, nR = map(int, ln.split())
        return [tuple(map(int, f.readline().split())) for _ in range(nP)]


def norm(v, p):
    v = [x % p for x in v]
    for x in v:
        if x:
            i = pow(x, p - 2, p); return tuple(y * i % p for y in v)
    raise ValueError('zero vector')


def expand(p, spec, reps):
    """union of the orbits of the points in reps under the group of spec (BFS on normalised coordinates)."""
    gens = groups.gens_for(spec, p)
    out = set()
    for r in reps:
        s = norm(r, p)
        if s in out: continue
        out.add(s); fr = [s]
        while fr:
            nf = []
            for v in fr:
                for g in gens:
                    w = norm([g[i][0] * v[0] + g[i][1] * v[1] + g[i][2] * v[2] for i in range(3)], p)
                    if w not in out: out.add(w); nf.append(w)
            fr = nf
    return sorted(out)


if __name__ == '__main__':
    p, spec, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    mo = int(sys.argv[4]) if len(sys.argv) > 4 else MAXORB
    mz = float(sys.argv[5]) if len(sys.argv) > 5 else MAXNZ
    print(build(p, spec, out, mo, mz))
