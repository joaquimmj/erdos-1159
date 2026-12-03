#!/usr/bin/env python3
"""For each prime-order class rep g of PGL(3,q) (from classes_q{q}.json), decide whether some <g>-invariant set
meets every line in 1..C points. Variables = <g>-orbits on points. One constraint per <g>-orbit of lines
(|S ∩ gL| = |S ∩ L| for invariant S). Weighted card. constraint sum_O w_O x_O in [1,C], w_O = |O ∩ L|:
  at least 1  : clause (x_O : w_O > 0)
  at most  C  : for every inclusion-minimal set T of orbits with sum_T w >= C+1: clause (-x_O : O in T)
               (an assignment violates <=C iff its true set contains such a minimal T: exact, no aux vars).
Solver: CaDiCaL with DRAT proof, checked by drat-trim. SAT models are written out and checked with verify.py.
usage: orbsat.py q C [timeout_s] [only_index...]
"""
import sys, os, json, subprocess, time, hashlib, itertools

TOOLS = os.environ.get('TOOLS', 'tools')  # holds cadical/build/cadical and drat-trim/drat-trim
CADICAL = f'{TOOLS}/cadical/build/cadical'
DRATTRIM = f'{TOOLS}/drat-trim/drat-trim'
VERIFY = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'src', 'verify.py')
HERE = os.path.dirname(os.path.abspath(__file__))

def norm(v, q):
    v = [x % q for x in v]
    for x in v:
        if x:
            inv = pow(x, -1, q); return tuple(y * inv % q for y in v)

def plane(q):
    pts = sorted({norm(v, q) for v in itertools.product(range(q), repeat=3) if any(v)})
    idx = {P: i for i, P in enumerate(pts)}
    lines = [frozenset(i for i, P in enumerate(pts) if sum(a * b for a, b in zip(L, P)) % q == 0) for L in pts]
    assert len(pts) == q * q + q + 1 and all(len(l) == q + 1 for l in lines)
    return pts, idx, lines

def cycles(perm):
    seen, out = set(), []
    for s in range(len(perm)):
        if s in seen: continue
        c, x = [], s
        while x not in seen:
            seen.add(x); c.append(x); x = perm[x]
        out.append(c)
    return out

def minimal_sets(items, C):
    """items: list of (var, w). Yield inclusion-minimal subsets with total weight >= C+1."""
    items = sorted(items, key=lambda t: -t[1])
    out = []
    def rec(start, chosen, tot):
        if tot >= C + 1:
            if tot - min(w for _, w in chosen) <= C: out.append([v for v, _ in chosen])
            return
        for i in range(start, len(items)):
            rec(i + 1, chosen + [items[i]], tot + items[i][1])
    rec(0, [], 0)
    return out

def build(q, C, A, pts, idx, lines):
    perm = [idx[norm([sum(A[i][j] * P[j] for j in range(3)) for i in range(3)], q)] for P in pts]
    orbs = cycles(perm)
    orb_of = {}
    for k, o in enumerate(orbs):
        for x in o: orb_of[x] = k + 1
    line_idx = {l: i for i, l in enumerate(lines)}
    lperm = [line_idx[frozenset(perm[x] for x in l)] for l in lines]
    lorbs = cycles(lperm)
    clauses = []
    for lo in lorbs:
        L = lines[lo[0]]
        w = {}
        for x in L: w[orb_of[x]] = w.get(orb_of[x], 0) + 1
        clauses.append(sorted(w))
        clauses += [[-v for v in T] for T in minimal_sets(list(w.items()), C)]
    return orbs, lorbs, clauses

def normalizer(A, q, r):
    """All X in PGL(3,q) with X A X^-1 = mu A^k (mu in F_q^*, 1<=k<r), i.e. N_PGL(<g>), by solving the
    linear systems X A = mu A^k X and keeping invertible solutions (normalised: first nonzero entry 1)."""
    import numpy as np
    sys.path.insert(0, HERE)
    from classes import nullspace, mat_pow
    out = set()
    for k in range(1, r):
        Ak = mat_pow(tuple(map(tuple, A)), k, q)
        for mu in range(1, q):
            rows = []
            for i in range(3):
                for j in range(3):
                    row = [0] * 9
                    for t in range(3):
                        row[3 * i + t] += A[t][j]          # X_it A_tj
                        row[3 * t + j] -= mu * Ak[i][t]    # mu Ak_it X_tj
                    rows.append([x % q for x in row])
            B = nullspace(rows, q)
            if not B: continue
            B = np.array(B, dtype=np.int64); d = len(B)
            co = np.indices((q,) * d, dtype=np.int64).reshape(d, -1).T
            X = (co @ B) % q
            a, b, c, d_, e, f, g, h, i = X.T
            det = (a * (e * i - f * h) - b * (d_ * i - f * g) + c * (d_ * h - e * g)) % q
            X = X[det != 0]
            first = X[np.arange(len(X)), (X != 0).argmax(1)]
            inv = np.array([0] + [pow(int(v), -1, q) for v in range(1, q)], dtype=np.int64)
            X = (X * inv[first][:, None]) % q
            out.update(map(tuple, X.tolist()))
    return sorted(out)

def lex_clauses(perms, nv):
    """x <=_lex sigma(x) for each sigma (sound for any subset of the symmetry group: the lex-least
    member of each orbit of solutions satisfies all of them). Aux var e_i = 'prefix before i equal'."""
    cl = []; top = nv
    for sg in perms:
        if all(sg[i] == i for i in range(nv)): continue
        e = top + 1; top += 1; cl.append([e])
        for i in range(nv):
            x, y = i + 1, sg[i] + 1
            if x == y: continue
            e2 = top + 1; top += 1
            cl += [[-e, -x, y], [-e, -x, e2], [-e, y, e2]]
            e = e2
    return cl, top

def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    return h.hexdigest()

def main():
    q, C = int(sys.argv[1]), int(sys.argv[2])
    tmo = int(sys.argv[3]) if len(sys.argv) > 3 else 1800
    args = sys.argv[4:]
    lexk = 0
    if '--lex' in args:
        i = args.index('--lex'); lexk = int(args[i + 1]); del args[i:i + 2]
    only = set(map(int, args))
    reps = json.load(open(f'{HERE}/classes_q{q}.json'))['reps']
    pts, idx, lines = plane(q)
    d = f'{HERE}/q{q}_c{C}'; os.makedirs(d, exist_ok=True)
    for n, rep in enumerate(reps):
        if only and n not in only: continue
        A = rep['A']
        orbs, lorbs, clauses = build(q, C, A, pts, idx, lines)
        nv = len(orbs); ntot = nv; nN = None
        if lexk:
            import random
            N = normalizer(A, q, rep['r']); nN = len(N)
            orb_of = {x: k for k, o in enumerate(orbs) for x in o}
            rnd = random.Random(1159); sample = N if len(N) <= lexk else rnd.sample(N, lexk)
            perms = []
            for X in sample:
                M = [X[0:3], X[3:6], X[6:9]]
                pp = [idx[norm([sum(M[i][j] * P[j] for j in range(3)) for i in range(3)], q)] for P in pts]
                sg = [orb_of[pp[o[0]]] for o in orbs]
                assert all(orb_of[pp[x]] == sg[k] for k, o in enumerate(orbs) for x in o), 'not a normalizer element'
                perms.append(sg)
            lc, ntot = lex_clauses(perms, nv); clauses = clauses + lc
        cnf = f'{d}/g{n:02d}_r{rep["r"]}{"_lex%d" % lexk if lexk else ""}.cnf'
        with open(cnf, 'w') as f:
            f.write(f'c PG(2,{q}) C={C} orbit model, g = {A} (prime order {rep["r"]}, RCF type {rep["type"]})\n')
            f.write(f'p cnf {ntot} {len(clauses)}\n')
            for c in clauses: f.write(' '.join(map(str, c)) + ' 0\n')
        sizes = {}
        for o in orbs: sizes[len(o)] = sizes.get(len(o), 0) + 1
        proof = cnf[:-4] + '.drat'; log = cnf[:-4] + '.log'
        t0 = time.time()
        with open(log, 'w') as lf:
            rc = subprocess.run(['nice', '-n', '10', 'timeout', str(tmo), CADICAL, '-q', '--no-binary', cnf, proof],
                                stdout=lf, stderr=subprocess.STDOUT).returncode
        dt = time.time() - t0
        res = dict(n=n, r=rep['r'], normalizer_order=nN, lex=lexk, type=rep['type'], A=A, orbits=nv, orbit_sizes=dict(sorted(sizes.items())),
                   line_orbits=len(lorbs), clauses=len(clauses), solver_rc=rc, time_s=round(dt, 2), cnf=cnf,
                   cnf_sha256=sha(cnf))
        if rc == 20:
            res['verdict'] = 'UNSAT'
            t1 = time.time()
            out = subprocess.run(['nice', '-n', '10', 'timeout', str(4 * tmo), DRATTRIM, cnf, proof, '-t', str(4 * tmo)],
                                 capture_output=True, text=True).stdout
            vl = [l for l in out.splitlines() if l.startswith('s ')]
            res['drat_trim'] = vl[-1] if vl else 'NO s LINE'
            res['drat_time_s'] = round(time.time() - t1, 2)
            res['proof_sha256'] = sha(proof)
            res['proof_bytes'] = os.path.getsize(proof)
            with open(cnf[:-4] + '.dratcheck', 'w') as f: f.write(out)
        elif rc == 10:
            res['verdict'] = 'SAT'
            true = set()
            for line in open(log):
                if line.startswith('v '): true.update(int(t) for t in line.split()[1:] if 0 < int(t) <= nv)
            S = sorted(x for k in true for x in orbs[k - 1])
            model = cnf[:-4] + '.model.txt'
            with open(model, 'w') as f:
                f.write(f'# PG(2,{q}) set invariant under g={A}, |S|={len(S)}\n')
                for x in S: f.write(' '.join(map(str, pts[x])) + '\n')
            v = subprocess.run(['python3', VERIFY, model, str(q), str(C)], capture_output=True, text=True)
            res['size'] = len(S); res['model'] = model; res['verify'] = v.stdout.strip().replace('\n', ' | ')
        else:
            res['verdict'] = 'UNKNOWN'
        if os.path.exists(proof) and res['verdict'] != 'UNSAT': os.remove(proof)
        print(json.dumps(res), flush=True)

if __name__ == '__main__':
    main()
