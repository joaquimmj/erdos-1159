"""Group-invariant, size-capped SAT for (1..C)-sets in PG(2,p), p prime.

A G-invariant set is a union of G-orbits on points; the load of a line depends only on its G-orbit.
Variables: one per point orbit. Constraints per line-orbit representative: load >= 1 and (multiplicity-weighted)
load <= C (Sinz sequential counter), plus the weighted size constraint sum |O_i| x_i <= B (order encoding:
y[i][j] = "weight of the selected orbits among the first i is >= j"; only the sound implication direction).

Groups come from gsweep.py / groups3.py (unmodified copies of compute/sweep/gsweep.py and groups3.py).
Every SAT answer is re-checked by brute force over all p^2+p+1 lines (homogeneous coordinates).

Library use: prep(p, spec) -> data; solve(data, C, B, timeout) -> (status, S or None).
CLI: gsat_size.py p C B spec timeout [outfile]
"""
import sys, os, time, subprocess, tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gsweep import gens_for, orbits, all_points, inv_mod_mat, atmost_seq

CADICAL = os.environ.get('CADICAL', 'cadical')


def prep(p, spec):
    P = all_points(p)
    gens = gens_for(spec, p)
    plab, nP = orbits(gens, p, P)
    lgens = [inv_mod_mat(g, p).T % p for g in gens]
    llab, nL = orbits(lgens, p, P)
    first = np.full(nL, -1)
    for i in range(len(llab) - 1, -1, -1): first[llab[i]] = i
    sizes = np.bincount(plab, minlength=nP)
    lsizes = np.bincount(llab, minlength=nL)
    rows = []
    for li in first:
        on = np.nonzero((P @ P[li]) % p == 0)[0]
        cnt = np.bincount(plab[on], minlength=nP)
        nz = np.nonzero(cnt)[0]
        rows.append((nz, cnt[nz]))
    return dict(p=p, spec=spec, P=P, plab=plab, nP=nP, nL=nL, sizes=sizes, lsizes=lsizes, rows=rows)


def build(d, C, B):
    nP, sizes, rows = d['nP'], d['sizes'], d['rows']
    cl = []; top = nP
    forced = set()
    for nz, c in rows:
        for o, w in zip(nz, c):
            if w > C: forced.add(int(o))
    # orbits heavier than B can never be used
    for o in range(nP):
        if sizes[o] > B: forced.add(o)
    for o in forced: cl.append([-(o + 1)])
    for nz, c in rows:
        ok = [(int(o), int(w)) for o, w in zip(nz, c) if int(o) not in forced]
        if not ok: return None, None
        cl.append([o + 1 for o, _ in ok])
        wl = [o + 1 for o, w in ok for _ in range(w)]
        if len(wl) > C:
            c2, top = atmost_seq(wl, C, top); cl += c2
    # weighted size <= B, order encoding over the allowed orbits
    allowed = [o for o in range(nP) if o not in forced]
    prev = {}  # j -> var  ("sum so far >= j"), j = 1..B+1
    for o in allowed:
        w = int(sizes[o]); cur = {}
        def var(j):
            nonlocal top
            if j not in cur: top += 1; cur[j] = top
            return cur[j]
        for j, v in prev.items():          # carry
            cl.append([-v, var(j)])
        cl.append([-(o + 1), var(min(w, B + 1))])   # x alone
        for j, v in prev.items():          # x plus previous
            cl.append([-(o + 1), -v, var(min(j + w, B + 1))])
        prev = cur
        if B + 1 in prev: cl.append([-prev[B + 1]])
    return cl, top


def check(p, P, S, C):
    loads = ((P @ P[S].T) % p == 0).sum(1)   # all_points doubles as the line list (dual coordinates)
    return int(loads.min()), int(loads.max()), loads


def solve(d, C, B, timeout):
    cl, top = build(d, C, B)
    if cl is None: return 'UNSAT0', None
    fd, cnf = tempfile.mkstemp(suffix='.cnf'); os.close(fd)
    with open(cnf, 'w') as f:
        f.write(f"p cnf {top} {len(cl)}\n")
        f.write(''.join(' '.join(map(str, c)) + ' 0\n' for c in cl))
    pr = subprocess.run([CADICAL, '-q', '-t', str(max(1, int(timeout))), cnf], capture_output=True, text=True)
    os.unlink(cnf)
    st = 'TIMEOUT'; mod = []
    for ln in pr.stdout.splitlines():
        if ln.startswith('s SATISFIABLE'): st = 'SAT'
        elif ln.startswith('s UNSATISFIABLE'): st = 'UNSAT'
        elif ln.startswith('v '): mod += [int(x) for x in ln[2:].split()]
    if st != 'SAT': return st, None
    pos = set(x for x in mod if x > 0)
    sel = [o for o in range(d['nP']) if (o + 1) in pos]
    S = np.nonzero(np.isin(d['plab'], sel))[0]
    lo, hi, _ = check(d['p'], d['P'], S, C)
    assert lo >= 1 and hi <= C and len(S) <= B, (lo, hi, len(S), B)
    return 'SAT', S


def write_set(path, d, S, C, note=''):
    p = d['p']; P = d['P']
    lo, hi, loads = check(p, P, S, C)
    hist = dict(zip(*np.unique(loads, return_counts=True)))
    with open(path, 'w') as f:
        f.write(f"# PG(2,{p}) (1..{hi})-set, |S|={len(S)}, invariant under {d['spec']} {note}\n")
        f.write(f"# loads {{{', '.join(f'{int(k)}:{int(v)}' for k, v in hist.items())}}}\n")
        for v in P[S]: f.write(f"{v[0]} {v[1]} {v[2]}\n")


if __name__ == '__main__':
    p, C, B = map(int, sys.argv[1:4]); spec = sys.argv[4]; T = float(sys.argv[5])
    t = time.time(); d = prep(p, spec)
    st, S = solve(d, C, B, T)
    print(p, C, B, spec, st, None if S is None else len(S), 'nP=%d' % d['nP'], '%.1fs' % (time.time() - t))
    if S is not None and len(sys.argv) > 6: write_set(sys.argv[6], d, S, C)
