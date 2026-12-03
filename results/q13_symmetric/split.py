#!/usr/bin/env python3
"""Case split of one orbit model (class index n of classes_q{q}.json) by the fixed points of g.
F = <g>-orbits of size 1. N = N_PGL(<g>) permutes F. Cases: one representative U per N-orbit on subsets of F
with |U| <= maxk (|S ∩ F| <= maxk is forced when F contains a line's worth... we do NOT assume it: see below).
Exhaustive: if S is a solution, U' = S∩F; some n in N maps U' to its orbit representative U, n(S) is a
solution with n(S)∩F = U. Subsets with |U| > maxk are covered by an extra case "at least maxk+1 of F"
(handled with plain clauses, no symmetry breaking) unless maxk >= |F|.
Each case: units fixing F to U, plus lex-leader constraints for a sample of Stab_N(U) (sound: Stab_N(U)
preserves the case). usage: split.py q C n timeout maxk [lexk] [fixed|small:m]
"""
import sys, os, json, itertools, subprocess, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orbsat import plane, build, normalizer, lex_clauses, norm, sha, CADICAL, DRATTRIM, HERE

q, C, n, tmo, maxk = map(int, sys.argv[1:6])
lexk = int(sys.argv[6]) if len(sys.argv) > 6 else 300
rep = json.load(open(f'{HERE}/classes_q{q}.json'))['reps'][n]
A = rep['A']
pts, idx, lines = plane(q)
orbs, lorbs, base = build(q, C, A, pts, idx, lines)
nv = len(orbs)
orb_of = {x: k for k, o in enumerate(orbs) for x in o}
N = normalizer(A, q, rep['r'])
perms = []
for X in N:
    M = [X[0:3], X[3:6], X[6:9]]
    pp = [idx[norm([sum(M[i][j] * P[j] for j in range(3)) for i in range(3)], q)] for P in pts]
    sg = [orb_of[pp[o[0]]] for o in orbs]
    assert all(orb_of[pp[x]] == sg[k] for k, o in enumerate(orbs) for x in o)
    perms.append(tuple(sg))
perms = sorted(set(perms))
# V: the variables split on. default: fixed points of g. 'small:m' (7th arg): all variables lying in N-orbits of size <= m
# (any N-invariant V works: N maps the case set to itself).
vmode = sys.argv[7] if len(sys.argv) > 7 else 'fixed'
if vmode == 'fixed':
    F = [k for k, o in enumerate(orbs) if len(o) == 1]
else:
    m = int(vmode.split(':')[1])
    F = sorted(k for k in range(nv) if len({sg[k] for sg in perms}) <= m)
assert all(sorted(sg[x] for x in F) == F for sg in perms), 'V not N-invariant'
print(f'# q={q} n={n} r={rep["r"]} orbits={nv} |F|={len(F)} |N|={len(N)} distinct orbit perms={len(perms)}', flush=True)
# orbit representatives of subsets of F with |U| <= maxk
seen, reps = set(), []
for k in range(0, min(maxk, len(F)) + 1):
    for U in itertools.combinations(F, k):
        U = frozenset(U)
        if U in seen: continue
        orbit = {frozenset(sg[x] for x in U) for sg in perms}
        seen |= orbit
        reps.append((U, len(orbit)))
total = sum(m for _, m in reps)
assert total == sum(len(list(itertools.combinations(F, k))) for k in range(0, min(maxk, len(F)) + 1))
print(f'# {len(reps)} cases cover {total} subsets of F with |U|<={maxk}', flush=True)
d = f'{HERE}/q{q}_c{C}_split_g{n:02d}' + ('' if vmode == 'fixed' else '_' + vmode.replace(':', '')); os.makedirs(d, exist_ok=True)
cases = [('U', U, m) for U, m in reps]
if maxk < len(F): cases.append(('big', None, None))
rnd = random.Random(1159)
for ci, (kind, U, m) in enumerate(cases):
    cl = list(base); top = nv
    if kind == 'U':
        cl += [[x + 1] if x in U else [-(x + 1)] for x in F]
        stab = [sg for sg in perms if frozenset(sg[x] for x in U) == U]
        samp = stab if len(stab) <= lexk else rnd.sample(stab, lexk)
        lc, top = lex_clauses(samp, nv); cl += lc
        desc = dict(U=sorted(U), orbit_size=m, stab=len(stab))
    else:
        # at least maxk+1 of F: for every set of |F|-maxk fixed vars, one is true
        cl += [[x + 1 for x in T] for T in itertools.combinations(F, len(F) - maxk)]
        desc = dict(U=f'>= {maxk + 1} of F')
    cnf = f'{d}/case{ci:03d}.cnf'
    with open(cnf, 'w') as f:
        f.write(f'p cnf {top} {len(cl)}\n')
        for c in cl: f.write(' '.join(map(str, c)) + ' 0\n')
    proof = cnf[:-4] + '.drat'; log = cnf[:-4] + '.log'
    t0 = time.time()
    with open(log, 'w') as lf:
        rc = subprocess.run(['nice', '-n', '10', 'timeout', str(tmo), CADICAL, '-q', '--no-binary', cnf, proof], stdout=lf, stderr=subprocess.STDOUT).returncode
    res = dict(case=ci, **desc, rc=rc, time_s=round(time.time() - t0, 2), cnf_sha256=sha(cnf))
    if rc == 20:
        out = subprocess.run(['nice', '-n', '10', DRATTRIM, cnf, proof, '-t', '20000'], capture_output=True, text=True).stdout
        vl = [l for l in out.splitlines() if l.startswith('s ')]
        res.update(verdict='UNSAT', drat_trim=vl[-1] if vl else 'NO s LINE', proof_sha256=sha(proof))
        os.remove(proof)  # keep disk small; sha recorded, re-creatable from the CNF
    elif rc == 10:
        true = set()
        for line in open(log):
            if line.startswith('v '): true.update(int(t) for t in line.split()[1:] if 0 < int(t) <= nv)
        S = sorted(x for k in true for x in orbs[k - 1])
        model = cnf[:-4] + '.model.txt'
        with open(model, 'w') as f:
            for x in S: f.write(' '.join(map(str, pts[x])) + '\n')
        v = subprocess.run(['python3', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'src', 'verify.py'), model, str(q), str(C)], capture_output=True, text=True)
        res.update(verdict='SAT', model=model, verify=v.stdout.strip())
    else:
        res.update(verdict='UNKNOWN')
        if os.path.exists(proof): os.remove(proof)
    print(json.dumps(res), flush=True)
