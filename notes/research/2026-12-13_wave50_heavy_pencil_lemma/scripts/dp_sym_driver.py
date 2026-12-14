"""Driver: E(p, C, hmax) under small diagonal symmetry groups diag(al, be, 1) (fixing V, L0, L1).
Stops at the first SAT for each (p, C).  SAT under a symmetry is a genuine witness; UNKNOWN/UNSAT under a
symmetry says nothing about the unrestricted instance."""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dp_sat import run


def order(a, p):
    k, x = 1, a % p
    while x != 1:
        x = x * a % p; k += 1
    return k


def candidates(p):
    out = [((p - 1, p - 1),)]                       # central homology -1
    for d in sorted({d for d in range(3, p) if (p - 1) % d == 0}):
        lam = next(a for a in range(2, p) if order(a, p) == d)
        for k in range(0, d):
            out.append(((lam, pow(lam, k, p)),))
    return out


if __name__ == '__main__':
    p, C, hmax, T, solver, work, outf = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6], sys.argv[7]
    maxtries = int(sys.argv[8]) if len(sys.argv) > 8 else 12
    for sym in candidates(p)[:maxtries]:
        r = run(p, C, hmax, (), T, work, solver_bin=solver, proof=False, sym=sym)
        with open(outf, 'a') as f:
            f.write(json.dumps(r) + '\n')
        print(json.dumps({k: r.get(k) for k in ('q', 'C', 'sym', 'status', 'time')}), (r.get('minimal') or {}).get('s'), flush=True)
        if r['status'] == 'SAT':
            break
