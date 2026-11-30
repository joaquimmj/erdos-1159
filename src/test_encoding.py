#!/usr/bin/env python3
"""Checks the CNF encoding against known certificates (SAT side) and a bad set (must fail)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from gen_cnf import build, norm

def satisfied_by(cnf, xs):
    val = {v: xs[v - 1] for v in range(1, len(xs) + 1)}
    changed = True
    while changed:  # unit-propagate auxiliaries upward
        changed = False
        for c in cnf.clauses:
            if any(val.get(abs(l)) == (l > 0) for l in c):
                continue
            free = [l for l in c if abs(l) not in val]
            if len(free) == 1:
                val[abs(free[0])] = free[0] > 0; changed = True
    for v in range(1, cnf.n + 1):
        val.setdefault(v, False)
    return all(any(val[abs(l)] == (l > 0) for l in c) for c in cnf.clauses)

def load(path, p):
    return {norm(map(int, l.split()), p) for l in open(path) if l.strip() and not l.startswith("#")}

def check(p, C, path, expect):
    pts, cnf = build(p, C)
    S = load(path, p)
    xs = [P in S for P in pts]
    got = satisfied_by(cnf, xs)
    print(f"p={p} C={C} {path}: encoding {'accepts' if got else 'rejects'} (expected {'accept' if expect else 'reject'})")
    assert got == expect

here = os.path.join(os.path.dirname(__file__), "..", "results")
check(11, 4, f"{here}/q11_cap4.txt", True)
check(13, 5, f"{here}/q13_cap5.txt", True)
check(13, 4, f"{here}/q13_cap5.txt", False)   # has 5-secants, must be rejected at cap 4
check(11, 3, f"{here}/q11_cap4.txt", False)
print("encoding tests passed")
