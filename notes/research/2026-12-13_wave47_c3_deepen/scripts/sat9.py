"""Exact decision of (1..4)-set sizes of PG(2,9): CNF + CaDiCaL (DRAT) + drat-trim.

Encoding (all implied constraints are proved in memo.md, Section 1):
  * point variables X_i, per line a totaliser with outputs o_k = [x_L >= k]; 1 <= x_L <= 4; |S| = s;
  * global line-type counts from the moments (Lemma 1.1):  #{L : x_L in {2,3}} = F(s),
    t3 + 3 t4 = K(s)  (K = s(s-1)/2 - 2(q-... ) see moments());
  * symmetry breaking (Lemma 1.2): P = (0,0,1) on three 4-secants x=0, y=0, x=y, and
    (1,0,1), (1,0,0), (0,1,0) in S.
Usage: python3 sat9.py OUTDIR TIMEOUT s [s ...]  (env CADICAL, DRATTRIM = binaries)
Prints sha256 of the CNF and of the DRAT proof; the proof itself stays in OUTDIR (scratch, not in the repo).
"""
import os, sys, subprocess, time, hashlib
from pysat.formula import CNF, IDPool
from pysat.card import CardEnc, EncType, ITotalizer
import plane
CUBE_T3 = int(os.environ['T3']) if 'T3' in os.environ else None
LOCAL = os.environ.get('LOCAL', '1') == '1'

q = 9


def moments(s, q=9):
    N = q * q + q + 1
    # t1+t2+t3+t4 = N ; sum x t_x = s(q+1) ; sum x(x-1) t_x = s(s-1)
    # => F = t2 + t3 and K = t3 + 3 t4 determined by s
    A = s * (q + 1); B = s * (s - 1)
    # sum (x-1)(x-2)/2 t = t3 + 3 t4 = (B - 2A + 2N)/2 ... (x-1)(x-2)/2 = (x(x-1) - 2x + 2)/2
    K = (B - 2 * A + 2 * N) // 2
    # sum (x-1)(4-x) t = 2 t2 + 2 t3 = -B + 4A - 4N ... (x-1)(4-x) = -x(x-1) + 4x - 4
    F = (-B + 4 * A - 4 * N) // 2
    return F, K


def build(P, s):
    F, K = moments(s)
    pool = IDPool(start_from=P.N + 1)
    X = [i + 1 for i in range(P.N)]
    cnf = CNF()
    D, T3, T4, OUT = [], [], [], []
    for j, L in enumerate(P.lines):
        lits = [X[i] for i in L]
        tot = ITotalizer(lits, ubound=5, top_id=pool.top)
        pool.occupy(pool.top + 1, tot.top_id); pool.top = tot.top_id
        cnf.extend(tot.cnf.clauses)
        o = tot.rhs  # o[k-1] <-> count >= k
        cnf.append([o[0]]); cnf.append([-o[4]])
        d = pool.id(('D', j)); t3 = pool.id(('T3', j)); t4 = o[3]
        # d <-> o2 & -o4 ; t3 <-> o3 & -o4
        cnf.extend([[-d, o[1]], [-d, -o[3]], [d, -o[1], o[3]]])
        cnf.extend([[-t3, o[2]], [-t3, -o[3]], [t3, -o[2], o[3]]])
        D.append(d); T3.append(t3); T4.append(t4); OUT.append(o)
    cnf.extend(CardEnc.equals(X, bound=s, vpool=pool, encoding=EncType.totalizer).clauses)
    cnf.extend(CardEnc.equals(D, bound=F, vpool=pool, encoding=EncType.totalizer).clauses)
    # t3 + 3 t4 = K : unary totalisers
    def unary(lits, ub):
        t = ITotalizer(lits, ubound=ub, top_id=pool.top)
        pool.occupy(pool.top + 1, t.top_id); pool.top = t.top_id
        cnf.extend(t.cnf.clauses)
        return t.rhs
    u3 = unary(T3, min(len(T3), F + 1)); u4 = unary(T4, len(T4))
    def ge(u, k):  # literal for count >= k (k>=1)
        return u[k - 1]
    for k4 in range(0, P.N + 1):
        k3 = K - 3 * k4
        # if t4 == k4 then t3 == k3
        cond = []
        if k4 >= 1: cond.append(-ge(u4, k4))
        if k4 + 1 <= len(u4): cond.append(ge(u4, k4 + 1))
        if k3 < 0 or k3 > F:
            cnf.append(cond)
            continue
        if k3 >= 1: cnf.append(cond + [ge(u3, k3)])
        if k3 + 1 <= len(u3): cnf.append(cond + [-ge(u3, k3 + 1)])
    if LOCAL:
        # implied local counting (Lemma 1.1(iii)): sum_{L ∋ X} (x_L - 1) = s - 1 if X in S, s - 10 if not
        for i in range(P.N):
            lits = [OUT[j][k] for j in P.ptlines[i] for k in (1, 2, 3)]
            u = unary(lits, s)
            a, b = s - 1, s - (q + 1)
            for val, guard in ((a, -X[i]), (b, X[i])):   # X -> count == a ; -X -> count == b
                if val >= 1: cnf.append([guard, u[val - 1]])
                if val + 1 <= len(u): cnf.append([guard, -u[val]])
    if CUBE_T3 is not None:   # cube: t3 == CUBE_T3 (cubes over all admissible t3 cover the case split)
        k3 = CUBE_T3
        if k3 >= 1: cnf.append([u3[k3 - 1]])
        if k3 + 1 <= len(u3): cnf.append([-u3[k3]])
    # symmetry breaking
    for Lc in ((0, 1, 0), (1, 0, 0), (1, 2, 0)):   # y=0, x=0, x-y=0 (x+2y=0)
        lits0 = [X[i] for i in P.lines[P.lidx[P.norm(Lc)]]]
        cnf.extend(CardEnc.atleast(lits0, bound=4, vpool=pool, encoding=EncType.seqcounter).clauses)
    for v in ((0, 0, 1), (1, 0, 1), (1, 0, 0), (0, 1, 0)):
        cnf.append([X[P.P(v)]])
    return cnf


def sha(f):
    h = hashlib.sha256()
    with open(f, 'rb') as fh:
        for b in iter(lambda: fh.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


if __name__ == '__main__':
    out = sys.argv[1]; TL = sys.argv[2]; sizes = list(map(int, sys.argv[3:]))
    CAD = os.environ['CADICAL']; DT = os.environ['DRATTRIM']
    P = plane.PG2(plane.field(q))
    for s in sizes:
        F, K = moments(s)
        f = os.path.join(out, f'q9_s{s}' + (f'_t3_{CUBE_T3}' if CUBE_T3 is not None else '') + '.cnf'); pr = f[:-4] + '.drat'
        cnf = build(P, s); cnf.to_file(f)
        t0 = time.time()
        r = subprocess.run(['nice', '-n', '19', 'timeout', TL, CAD, '-q', '--no-binary', f, pr], capture_output=True, text=True)
        st = [l for l in r.stdout.splitlines() if l.startswith('s ')]
        ts = time.time() - t0
        ver = '-'
        if st and 'UNSAT' in st[0]:
            c = subprocess.run(['nice', '-n', '19', DT, f, pr, '-t', '50000'], capture_output=True, text=True)
            ver = 'VERIFIED' if 's VERIFIED' in c.stdout else 'NOT-VERIFIED:' + c.stdout[-200:]
        elif st and 'SATISFIABLE' in st[0]:
            vals = [int(x) for l in r.stdout.splitlines() if l.startswith('v ') for x in l.split()[1:]]
            S = [i for i in range(P.N) if (i + 1) in vals]
            print('  witness', S, 'loads', sorted(set(P.loads(S))))
        print(f'q=9 s={s} F={F} K={K} vars={cnf.nv} clauses={len(cnf.clauses)} result={st} solve={ts:.1f}s drat={ver} '
              f'cnf_sha256={sha(f)} drat_sha256={sha(pr) if os.path.exists(pr) else "-"} drat_bytes={os.path.getsize(pr) if os.path.exists(pr) else 0}', flush=True)
