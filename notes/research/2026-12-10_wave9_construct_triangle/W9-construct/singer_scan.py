"""Union-of-Singer-coset family: for each prime p and divisor m of N, mu = D mod m;
cap lower bound max(mu); exact min cap of union of cosets of the index-m Singer subgroup via CP-SAT."""
import sys, json, time
from collections import Counter
from ortools.sat.python import cp_model
from singer import singer, divisors

def primes(a, b):
    return [n for n in range(max(a,2), b+1) if all(n % d for d in range(2, int(n**0.5)+1))]

def solve_1d(m, mu, C, tlim=10.0):
    supp = [c for c in range(m) if mu[c]]
    md = cp_model.CpModel()
    x = [md.NewBoolVar(f'x{t}') for t in range(m)]
    md.Add(x[0] == 1)
    for j in range(m):
        terms = [mu[c]*x[(c+j) % m] for c in supp]
        md.Add(sum(terms) >= 1); md.Add(sum(terms) <= C)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tlim; s.parameters.num_workers = 1
    r = s.Solve(md)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return 'SAT', [t for t in range(m) if s.Value(x[t])]
    if r == cp_model.INFEASIBLE: return 'UNSAT', None
    return 'UNKNOWN', None

if __name__ == '__main__':
    lo, hi, mmax, Cmax = map(int, sys.argv[1:5])
    out = []
    for p in primes(lo, hi):
        N, D = singer(p)
        best = None
        rows = []
        for m in divisors(N):
            if m < 2 or m > mmax or m == N: continue
            mu = [0]*m
            for d in D: mu[d % m] += 1
            mx = max(mu)
            rec = {'p': p, 'm': m, 'h': N//m, 'maxmu': mx, 'zeros': mu.count(0)}
            if mx <= Cmax:
                for C in range(mx, Cmax+1):
                    st, T = solve_1d(m, mu, C)
                    rec.setdefault('tries', []).append((C, st))
                    if st == 'SAT':
                        rec['cap'] = C; rec['T'] = T; rec['size'] = len(T)*(N//m); break
            rows.append(rec)
            if 'cap' in rec and (best is None or rec['cap'] < best['cap']): best = rec
        summ = [(r['m'], r['maxmu'], r.get('cap'), [t[1][0] for t in r.get('tries', [])]) for r in rows]
        print(p, N, 'best', None if best is None else (best['m'], best['cap'], best['size']), summ, flush=True)
        out.append(rows)
    json.dump(out, open(f'singer_scan_{lo}_{hi}.json', 'w'))
