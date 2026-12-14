"""Group-invariant CP-SAT search for (1..C)-sets in PG(2,q), q = 25, 49, 121 (char > 4).
usage: python3 dq_cap4.py q C timelimit job1,job2,...   (one core)"""
import sys, time, json
import numpy as np
from ortools.sat.python import cp_model
from dq_plane import GF, Plane, orbits, group_closure_size, energy_affine
from dq_groups import singer, torus2, sym2, diag, mpow, factor

PK = {25: (5, 2), 49: (7, 2), 121: (11, 2), 27: (3, 3), 9: (3, 2), 13: (13, 1), 23: (23, 1), 29: (29, 1)}


def jobs(F, Pl, name):
    q, p = F.q, F.p
    N = q * q + q + 1
    g = F.gen
    zeta = lambda m: F.pw(g, (q - 1) // m)
    out = []  # list of (matrix, frob)
    if name.startswith('singer'):
        m = int(name[6:])
        S = singer(F)
        out.append((mpow(F, S, N // m), 0))
    elif name.startswith('torus'):      # torus2 element of order m (m | q^2-1)
        m = int(name[5:])
        out.append((torus2(F, m), 0))
    elif name.startswith('diag'):       # diag(1, z, z^a), z of order m: 'diag12a5'
        m, a = name[4:].split('a'); m, a = int(m), int(a)
        z = zeta(m)
        out.append((diag(F, z, F.pw(z, a)), 0))
    elif name == 'baer':                # coordinate Frobenius x -> x^p (k = 2: Baer involution)
        out.append(([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 1))
    elif name.startswith('psl2p'):      # PSL(2,p) on the conic XZ = Y^2
        one, mone = 1, int(F.neg[1])
        out.append((sym2(F, (1, 1, 0, 1)), 0))
        out.append((sym2(F, (0, mone, 1, 0)), 0))
        if name == 'psl2p+frob':
            out.append(([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 1))
    elif name.startswith('pgl2p'):
        gp = next(x for x in range(2, p) if all(pow(x, (p - 1) // r, p) != 1 for r in factor(p - 1)))
        out.append((sym2(F, (1, 1, 0, 1)), 0))
        out.append((sym2(F, (0, 1, 1, 0)), 0))
        out.append((sym2(F, (gp, 0, 0, 1)), 0))
    elif name.startswith('conictorus'):  # torus of PGL(2,q) of order m | q+1 acting on conic, + optional dihedral involution
        m = int(name[10:].split('d')[0])
        # find 2x2 matrix with irreducible char poly whose projective order is m: use torus2 block then sym2
        A = torus2(F, m * (q - 1) if (q + 1) % m == 0 else m)  # not used
        raise NotImplementedError
    elif name.startswith('frobtorus'):   # Frobenius composed with torus element
        m = int(name[9:])
        out.append((torus2(F, m), 1))
    elif name.startswith('frobsinger'):
        m = int(name[10:])
        S = singer(F)
        out.append((mpow(F, S, N // m), 1))
    return out


def max_perspectivity_order(Pl, perms, cap=5000):
    """largest order of a perspectivity (element fixing a line pointwise) in the generated group; None if group too big"""
    N = Pl.N
    ident = np.arange(N, dtype=np.int32).tobytes(); seen = {ident}; frontier = [np.arange(N)]; elems = []
    while frontier:
        nf = []
        for h in frontier:
            for g in perms:
                k = np.asarray(g)[h]; t = k.astype(np.int32).tobytes()
                if t not in seen:
                    seen.add(t); nf.append(k); elems.append(k)
                    if len(seen) > cap:
                        return None, None
        frontier = nf
    best = 1
    for g in elems:
        fixed = np.zeros(N, dtype=bool); fixed[np.nonzero(g == np.arange(N))[0]] = True
        if fixed[Pl.lines].all(1).any():
            o, h = 1, g.copy()
            while not (h == np.arange(N)).all():
                h = g[h]; o += 1
            best = max(best, o)
    return best, len(seen)


def solve(q, C, tl, name, log):
    p, k = PK[q]
    F = GF(p, k); Pl = Plane(F)
    gens = jobs(F, Pl, name)
    perms = [Pl.apply(M, fr) for M, fr in gens]
    orb = orbits(Pl.N, perms)
    no = int(orb.max()) + 1
    persp, gsize = max_perspectivity_order(Pl, perms)
    # line constraints
    pats = {}
    for L in Pl.lines:
        c = np.bincount(orb[L], minlength=no)
        nz = tuple((int(i), int(c[i])) for i in np.nonzero(c)[0])
        pats[nz] = 1
    m = cp_model.CpModel()
    X = [m.NewBoolVar(f'x{j}') for j in range(no)]
    for nz in pats:
        if len(nz) == 1 and nz[0][1] > C:
            # a single orbit covering > C points of the line: it must be off; but then line unblocked
            pass
        e = sum(v * X[o] for o, v in nz)
        m.Add(e >= 1); m.Add(e <= C)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = 1
    s.parameters.random_seed = 1
    t = time.time()
    st = s.Solve(m)
    dt = time.time() - t
    res = dict(q=q, C=C, job=name, group_order=gsize, max_persp_order=persp, orbits=no, line_patterns=len(pats), status=s.StatusName(st), secs=round(dt, 1))
    S = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        chosen = [j for j in range(no) if s.Value(X[j])]
        S = [i for i in range(Pl.N) if orb[i] in set(chosen)]
        ld = Pl.loads(S)
        res['size'] = len(S); res['loads'] = [int(ld.min()), int(ld.max())]
        res['spectrum'] = {int(v): int((ld == v).sum()) for v in np.unique(ld)}
    log.write(json.dumps(res) + '\n'); log.flush()
    print(json.dumps(res), flush=True)
    return F, Pl, S


if __name__ == '__main__':
    q, C, tl = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    names = sys.argv[4].split(',')
    with open(f'../out/deepen_cap{C}_q{q}.jsonl', 'a') as log:
        for nm in names:
            F, Pl, S = solve(q, C, tl, nm, log)
            if S is not None:
                with open(f'../out/deepen_found_q{q}_C{C}_{nm}.txt', 'w') as f:
                    f.write(' '.join(map(str, S)) + '\n')
