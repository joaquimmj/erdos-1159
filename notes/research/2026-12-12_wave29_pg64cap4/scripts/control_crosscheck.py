"""(1) Positive control: the same Singer orbit model finds the known cap-4 sets of PG(2,16)
(cosets of the order-39 Singer subgroup).  (2) Independent re-solve of every INFEASIBLE
Singer-normaliser model of PG(2,64) with <= 160 orbits by plain SAT (pysat CaDiCaL,
totalizer cardinality encoding; no window constraint, cap 4 only)."""
import json, os, sys
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Cadical153

def gf_tables(n, poly):
    o = (1 << n) - 1; exp = [0]*o; x = 1
    for i in range(o):
        exp[i] = x; x <<= 1
        if x >> n: x ^= poly
    assert x == 1 and len(set(exp)) == o
    return exp

def singer(q, n, poly):
    exp = gf_tables(n, poly); o = (1 << n) - 1; N = q*q+q+1
    D = [i for i in range(N) if exp[i] ^ exp[(i*q) % o] ^ exp[(i*q*q) % o] == 0]
    assert len(D) == q+1
    return D, N

def orbits(N, gens):
    par = list(range(N))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for mu, a in gens:
        for x in range(N):
            r1, r2 = f(x), f((mu*x+a) % N)
            if r1 != r2: par[r1] = r2
    lab = {}; return [lab.setdefault(f(x), len(lab)) for x in range(N)], None

def sat_model(D, N, orb, cap=4):
    k = max(orb)+1; pool = IDPool(start_from=k+1); cnf = CNF()
    seen = set()
    for j in range(N):
        if orb[j] in seen: continue
        seen.add(orb[j])
        lits = [orb[(d+j) % N]+1 for d in D]          # multiset: repeated literal = weight
        cnf.append(sorted(set(lits)))                  # at least one
        enc = CardEnc.atmost(lits=lits, bound=cap, vpool=pool, encoding=EncType.totalizer)
        cnf.extend(enc.clauses)
    with Cadical153(bootstrap_with=cnf.clauses) as s:
        r = s.solve()
        if r:
            m = set(v for v in s.get_model() if 0 < v <= k)
            return True, [x for x in range(N) if orb[x]+1 in m]
        return False, None

# (1) control PG(2,16)
D16, N16 = singer(16, 12, (1<<12)|(1<<6)|(1<<4)|(1<<1)|1)
orb, _ = orbits(N16, [(1, 7)])
ok, S = sat_model(D16, N16, orb)
loads = [sum(1 for d in D16 if (d+j) % N16 in set(S)) for j in range(N16)] if ok else None
print("control PG(2,16) order-39 Singer subgroup:", ok, len(S) if ok else None,
      (min(loads), max(loads)) if ok else None)

# (2) cross-check PG(2,64)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from singer64 import D, N
agree = disagree = 0
for l in open(os.path.join(HERE, '..', 'data', 'singer_models_pass1.jsonl')):
    r = json.loads(l)
    if r['status'] != 'INFEASIBLE' or r['orbits'] > 160: continue
    gens = [(1, r['m'])] + ([(r['mu'], r['a'])] if r['mu'] != 1 else [])
    orb, _ = orbits(N, gens)
    ok, S = sat_model(D, N, orb)
    if ok:
        disagree += 1; print('DISAGREE', r)
    else:
        agree += 1
print('cross-check INFEASIBLE (<=160 orbits): agree', agree, 'disagree', disagree)
