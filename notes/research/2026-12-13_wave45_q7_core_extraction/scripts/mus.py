"""Group-MUS extraction over line constraints.

Each group (inst.py) gets a selector s_g; every CNF clause of the group gets -s_g appended.
  necessary(G)   : groups g such that G \\ {g} is SAT  (= groups in EVERY MUS)
  shrink(G, ...) : deletion-based group MUS (with clause-set refinement by the solver's core)
Solver: pysat Cadical153 with assumptions.
"""
import random
from pysat.solvers import Solver
from inst import clauses_of


class GroupSolver:
    def __init__(self, N, groups, name="cadical153"):
        self.groups = groups
        top = N
        cls = []
        for g in groups:
            c, top = clauses_of(g, top)
            cls.append(c)
        self.sel = list(range(top + 1, top + 1 + len(groups)))
        self.s = Solver(name=name)
        for i, cs in enumerate(cls):
            for c in cs:
                self.s.add_clause(c + [-self.sel[i]])

    def solve(self, idx):
        ok = self.s.solve(assumptions=[self.sel[i] for i in idx])
        if ok:
            return True, None
        core = set(self.s.get_core() or [])
        return False, [i for i in idx if self.sel[i] in core]

    def model(self, N):
        m = self.s.get_model()
        return [v for v in m[:N] if v > 0]


def shrink(gs, idx, seed=0, keep=()):
    """deletion MUS starting from the UNSAT group set idx; groups in keep are hard."""
    ok, core = gs.solve(idx)
    assert not ok
    cur = list(core) + [k for k in keep if k not in core]
    rnd = random.Random(seed)
    order = [i for i in cur if i not in keep]
    rnd.shuffle(order)
    crit = set(keep)
    for i in order:
        if i not in cur or i in crit:
            continue
        trial = [j for j in cur if j != i]
        ok, core = gs.solve(trial)
        if ok:
            crit.add(i)
        else:
            cur = [j for j in trial if j in set(core) or j in crit]
            for k in keep:
                if k not in cur:
                    cur.append(k)
    return sorted(cur)


def necessary(gs, idx):
    out = []
    for i in idx:
        ok, _ = gs.solve([j for j in idx if j != i])
        if ok:
            out.append(i)
    return out
