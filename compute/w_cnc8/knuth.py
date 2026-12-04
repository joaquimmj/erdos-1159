#!/usr/bin/env python3
"""Knuth-style random-probe estimate of the CPU cost of closing one q = 13 case (k, s) by the split tree
  depth 1: (t, M)  t in reps_t(13) = {3,2,4}, M in canon_X(13,k)       (part G R4+R5)   B1 = 3*|canon_X|
  depth 2: Z = S ∩ L2 \\ {P0}, 3-subset of 1..12, with --elz            (ENCODING §9, part C R8)  B2 = 220
  depth d >= 3: Zm = S ∩ {y = m x} \\ {P0} for the next m in sorted(M)  (part G --lx, as units)   B = 220
Every node is solved by CaDiCaL with a cap; a node not solved under its cap is split (one random child).
Probe estimate = sum_d W_d * cost_d (W_d = product of the branching factors down to d): an unbiased estimate of the
total CPU of the adaptive strategy "try with cap, split on timeout" (Knuth 1975). Probes are i.i.d.
usage: knuth.py k s probes seed --caps c1,c2,c3,... [--start 2] [--proof] [--solver path] [--drat path] [--work dir]
Prints one 'node' line per solver call and one 'probe' line per probe. No line counts as a proof by itself:
'VERIFIED' is printed only after drat-trim says 's VERIFIED'.
"""
import hashlib, os, random, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import combinations
from gen2 import build2, reps_t, canon_X
from gen_cube import plane, cases

P = 13
TRIPLES = list(combinations(range(1, P), 3))  # 220


def cnf_text(k, s, t, M, Z, lines_units):
    lo, hi = [c[2:] for c in cases(P) if c[:2] == (k, s)][0]
    pts, _, cnf = build2(P, k, s, lo, hi, drop=('pt', 't4'), l1=t, p0=set(M), size2=True,
                         l2=set(Z) if Z else None, elz=bool(Z))
    idx = {v: i for i, v in enumerate(pts)}
    cl = list(cnf.cl)
    for m, Zm in lines_units:  # same clauses as gen2 --lx m:Zm (units on the 13 points (1,m,z))
        for z in range(P):
            v = idx[(1, m, z)] + 1
            cl.append([v] if z in Zm else [-v])
    return f"p cnf {cnf.n} {len(cl)}\n" + "".join(" ".join(map(str, c)) + " 0\n" for c in cl)


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


def solve(text, cap, a, tag):
    f = os.path.join(a.work, tag + '.cnf'); d = os.path.join(a.work, tag + '.drat')
    open(f, 'w').write(text)
    cmd = [a.solver, '-q', f] + ([d] if a.proof else [])
    t0 = time.time()
    try:
        out = subprocess.run(['timeout', str(cap)] + cmd, capture_output=True, text=True).stdout
    except Exception as e:
        out = ''
    st = time.time() - t0
    v = next((l[2:].strip() for l in out.splitlines() if l.startswith('s ')), 'TIMEOUT')
    chk, ct, hp = '-', 0.0, '-'
    if v == 'UNSATISFIABLE' and a.proof:
        t1 = time.time()
        r = subprocess.run(['timeout', str(a.checkcap), a.drat, f, d, '-t', str(a.checkcap)],
                           capture_output=True, text=True).stdout
        ct = time.time() - t1
        chk = next((l.strip() for l in r.replace('\r', '\n').splitlines() if l.startswith('s ')), 'check-timeout')
        hp = sha(d)
    if v == 'SATISFIABLE':  # keep the model: a SAT leaf would be a cap-4 candidate, to be checked by verify.py
        open(os.path.join(a.work, tag + '.model'), 'w').write(out)
    hc = sha(f)
    for x in (f, d):
        if os.path.exists(x) and not (v == 'SATISFIABLE' and x == f): os.remove(x)
    return v, st, chk, ct, hc, hp


def main():
    av = sys.argv[1:]
    k, s, probes, seed = int(av[0]), int(av[1]), int(av[2]), int(av[3])
    opt = lambda f, d=None: av[av.index(f) + 1] if f in av else d
    class A: pass
    a = A()
    a.caps = [float(x) for x in opt('--caps', '600,300,300,300').split(',')]
    a.start = int(opt('--start', '2'))
    a.proof = '--proof' in av
    T = os.environ.get('TOOLS', '')
    a.solver = opt('--solver', os.path.join(T, 'cadical'))
    a.drat = opt('--drat', os.path.join(T, 'drat-trim'))
    a.checkcap = int(opt('--checkcap', '1800'))
    a.work = opt('--work', '.'); os.makedirs(a.work, exist_ok=True)
    a.maxdepth = int(opt('--maxdepth', '0'))  # >0: always descend to this depth, solving every node on the path
    deadline = time.time() + float(opt('--deadline', '1e9'))
    rng = random.Random(seed * 1000003 + k * 101 + s)
    TM = [(t, M) for t in reps_t(P) for M in canon_X(P, k)]
    pr = 0
    while pr < probes and time.time() < deadline:
        t, M = rng.choice(TM)
        W, est, depth, Z, units, path = len(TM), 0.0, 1, None, [], f"t={t} M={'.'.join(map(str, M))}"
        rest, per = sorted(M), []
        while True:
            if depth >= a.start:
                cap = a.caps[min(depth - a.start, len(a.caps) - 1)]
                tag = f"{k}-{s}-{seed}-{pr}-{depth}"
                v, st, chk, ct, hc, hp = solve(cnf_text(k, s, t, M, Z, units), cap, a, tag)
                est += W * (st + ct)
                per.append(f"d{depth}:{W * (st + ct):.4g}{'+' if v == 'TIMEOUT' else ''}")
                print(f"node {k}-{s} probe={pr} depth={depth} W={W} {path} {v} solve={st:.1f} check={ct:.1f} "
                      f"[{chk}] cnf={hc[:16]} proof={hp[:16]}", flush=True)
                if v != 'TIMEOUT' and depth >= a.maxdepth: break
            if depth == 1:
                Z = rng.choice(TRIPLES); path += f" Z={'.'.join(map(str, Z))}"
            elif rest:
                m = rest.pop(0); Zm = rng.choice(TRIPLES); units.append((m, set(Zm)))
                path += f" L{m}={'.'.join(map(str, Zm))}"
            else:
                print(f"node {k}-{s} probe={pr} no further split", flush=True); est = float('inf'); break
            W *= 220; depth += 1
        # est = cost of the adaptive strategy (Knuth); d<j>:x = cost of 'every node at depth j' (x+ = lower bound, timeout)
        print(f"probe {k}-{s} {pr} depth={depth} est_cpu_s={est:.4g} {' '.join(per)}", flush=True)
        pr += 1


if __name__ == '__main__':
    main()
