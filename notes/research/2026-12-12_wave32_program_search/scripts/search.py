#!/usr/bin/env python3
"""Evolutionary search over uniform formulas (grammar in engine.py).

Fitness of a formula = sum over screening primes of the repaired cap
(pure formula set, then deterministic greedy repair of the missed lines),
with the pure statistics (cap, missed lines, size) recorded as well.
Baseline: random sets of density K/p with the same repair (randbase.py).

usage: python3 search.py SEED GENERATIONS POP OUT.jsonl
"""
import sys, json, time, random
import numpy as np
from engine import Field, Geometry, eval_formula, fmt, MONOS

SCREEN = [31, 53, 79, 101]
MISS_MAX = 0.08  # above this missed-line fraction: no repair, fitness penalised

_cache = {}
def geo(q):
    if q not in _cache:
        F = Field(q)
        _cache[q] = (F, Geometry(F))
    return _cache[q]


def rand_poly(rng, need_xy=True):
    while True:
        n = rng.choice([1, 2, 2, 3])
        c = [0] * len(MONOS)
        for i in rng.sample(range(len(MONOS)), n):
            c[i] = rng.choice([-2, -1, 1, 1, 2])
        hx = any(c[i] and MONOS[i][0] for i in range(len(MONOS)))
        hy = any(c[i] and MONOS[i][1] for i in range(len(MONOS)))
        if not need_xy or (hx and hy):
            return c


def rand_sparse(rng):
    kind = rng.choice(['int', 'int', 'geo', 'sq'])
    poly = rand_poly(rng)
    if kind == 'int':
        return (poly, 'int', (rng.randrange(4), rng.randint(1, 7)))
    if kind == 'geo':
        return (poly, 'geo', (rng.randrange(3), rng.randint(1, 7)))
    return (poly, 'sq', (rng.randint(2, 5),))


def rand_filter(rng):
    kind = rng.choice(['res', 'frac', 'cmp'])
    if kind == 'res':
        m = rng.choice([2, 3, 4, 6])
        return (rand_poly(rng, False), 'res', (m, rng.randrange(m)))
    if kind == 'frac':
        den = rng.choice([2, 3, 4])
        return (rand_poly(rng, False), 'frac', (rng.randint(1, den - 1), den))
    return (rand_poly(rng, False), 'cmp', (rand_poly(rng, False),))


def rand_clause(rng):
    cl = [rand_sparse(rng)]
    for _ in range(rng.choice([0, 0, 1, 1, 2])):
        cl.append(rand_filter(rng))
    # a dense filter halves (roughly) the size; compensate K
    return cl


def rand_formula(rng):
    return {'clauses': [rand_clause(rng) for _ in range(rng.choice([1, 2, 2, 3]))],
            'inf': (rng.randint(0, 4), rng.randint(0, 1))}


def mutate(rng, f):
    f = json.loads(json.dumps(f))
    f['clauses'] = [[tuple(a) for a in cl] for cl in f['clauses']]
    op = rng.randrange(7)
    cls = f['clauses']
    ci = rng.randrange(len(cls))
    cl = [list(a) for a in cls[ci]]
    if op == 0:  # change K / params of sparse atom
        poly, kind, args = cl[0]
        args = list(args)
        args[-1] = max(1, args[-1] + rng.choice([-1, 1]))
        cl[0] = [poly, kind, tuple(args)]
    elif op == 1:  # tweak a polynomial coefficient
        ai = rng.randrange(len(cl))
        poly = list(cl[ai][0])
        poly[rng.randrange(len(poly))] = rng.choice([-2, -1, 0, 1, 2])
        if any(poly):
            cl[ai][0] = poly
    elif op == 2:
        cl[0] = list(rand_sparse(rng))
    elif op == 3:
        if len(cl) > 1 and rng.random() < 0.5:
            cl.pop(rng.randrange(1, len(cl)))
        else:
            cl.append(list(rand_filter(rng)))
    elif op == 4:
        if len(cls) > 1 and rng.random() < 0.5:
            cls.pop(ci); cl = None
        else:
            cls.append(rand_clause(rng))
    elif op == 5:
        k, v = f['inf']
        f['inf'] = (max(0, k + rng.choice([-1, 1])), v) if rng.random() < 0.7 else (k, 1 - v)
    else:
        ai = rng.randrange(len(cl))
        if len(cl) > 1 and ai > 0:
            cl[ai] = list(rand_filter(rng))
    if cl is not None:
        cls[ci] = [tuple(a) for a in cl]
    f['clauses'] = cls
    return f


def crossover(rng, f, g):
    cl = [c for c in f['clauses'] if rng.random() < 0.5] + [c for c in g['clauses'] if rng.random() < 0.5]
    if not cl:
        cl = [rng.choice(f['clauses'])]
    return {'clauses': cl[:4], 'inf': rng.choice([f['inf'], g['inf']])}


def evaluate(f, primes, repair=True):
    res = []
    for q in primes:
        F, G = geo(q)
        A, I, vert = eval_formula(F, f)
        cap, miss, size, LVL = G.score(A, I, vert)
        nlines = q * q + q + 1
        rc = None
        if repair and miss <= MISS_MAX * nlines:
            rc, added, *_ = G.repair(A, I, vert, LVL)
        res.append({'q': q, 'cap': int(cap), 'miss': miss, 'size': size, 'rcap': None if rc is None else int(rc)})
    return res


def fitness(res):
    return sum((r['rcap'] if r['rcap'] is not None else 60) for r in res)


def norm(f):
    return {'clauses': [[(list(map(int, a[0])), a[1], tuple(x if not isinstance(x, (list, tuple)) else list(map(int, x)) for x in a[2])) for a in cl] for cl in f['clauses']],
            'inf': tuple(int(v) for v in f['inf'])}


def main():
    seed, gens, pop_n, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rng = random.Random(seed)
    fo = open(out, 'w')
    pop = []
    t0 = time.time()
    seen = set()
    def add(f):
        f = norm(f)
        key = json.dumps(f)
        if key in seen:
            return None
        seen.add(key)
        r = evaluate(f, SCREEN)
        rec = {'f': f, 'res': r, 'fit': fitness(r), 'txt': fmt(f)}
        fo.write(json.dumps(rec) + '\n'); fo.flush()
        return rec
    while len(pop) < pop_n:
        rec = add(rand_formula(rng))
        if rec:
            pop.append(rec)
    for gen in range(gens):
        pop.sort(key=lambda r: r['fit'])
        elite = pop[:max(4, pop_n // 4)]
        kids = []
        tries = 0
        while len(kids) < pop_n - len(elite) and tries < 10 * pop_n:
            tries += 1
            r = rng.random()
            if r < 0.6:
                child = mutate(rng, rng.choice(elite)['f'])
            elif r < 0.85:
                child = crossover(rng, rng.choice(elite)['f'], rng.choice(elite)['f'])
            else:
                child = rand_formula(rng)
            rec = add(child)
            if rec:
                kids.append(rec)
        pop = elite + kids
        pop.sort(key=lambda r: r['fit'])
        b = pop[0]
        print(f"gen {gen} t={time.time()-t0:.0f}s best fit={b['fit']} {[(r['cap'], r['miss'], r['rcap']) for r in b['res']]} {b['txt']}", flush=True)
    fo.close()


if __name__ == '__main__':
    main()
