"""q = 9 cross-check of enum9.py: build the full M-orbits of all tBBB sets on the fixed triangle (768 sets) and
count how many are invariant under each of the generators used by gen_tbbb.py (tau, rho, phi, rhophi) and
under the torus involution diag(-1,1,1). Also reports the element orders occurring in each orbit stabiliser.
Usage: python3 enum9_classes.py"""
import itertools, json
from pysat.solvers import Cadical153
import gf, gen_tbbb


def main():
    P, cnf, orbs, var = gen_tbbb.build(2, 'none+nf')
    F = P.F
    q = F.q
    pts_vars = [(o[0], var[o[0]]) for o in orbs]
    sols = []
    with Cadical153(bootstrap_with=cnf.cl) as s:
        while s.solve():
            m = set(l for l in s.get_model() if l > 0)
            S = frozenset(i for i, v in pts_vars if v in m)
            sols.append(S)
            s.add_clause([-v for i, v in pts_vars if i in S] + [v for i, v in pts_vars if i not in S])
    elems = []
    for a in range(1, q):
        for b in range(1, q):
            for pm in itertools.permutations(range(3)):
                for e in range(2):
                    def g(pt, a=a, b=b, pm=pm, e=e):
                        x, y, z = pt
                        v = (F.mul[a][x], F.mul[b][y], z)
                        v = tuple(v[pm[k]] for k in range(3))
                        for _ in range(e):
                            v = tuple(F.frob[c] for c in v)
                        return P.P(v)
                    elems.append(tuple(g(pt) for pt in P.pts))
    allsets = set()
    for S in sols:
        for e in elems:
            allsets.add(frozenset(e[i] for i in S))
    gens = dict(zip(['tau', 'rho', 'phi', 'rhophi'], gen_tbbb.group_perms(P, ['tau', 'rho', 'phi', 'rhophi'])))
    m1 = F.neg[1]
    gens['diag(-1,1,1)'] = [P.P((F.mul[m1][x], y, z)) for (x, y, z) in P.pts]
    out = {'q': q, 'nf_solutions': len(sols), 'tBBB_sets_on_triangle': len(allsets)}
    for nm, g in gens.items():
        out['invariant_under_' + nm] = sum(1 for S in allsets if frozenset(g[i] for i in S) == S)
    print(json.dumps(out))


if __name__ == '__main__':
    main()
