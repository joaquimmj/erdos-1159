"""q = 9: enumerate ALL tBBB configurations on the fixed triangle with the torus normal form (every M-orbit meets it), group them into orbits of the
triangle stabiliser M = torus x| (S3 x Gal) and report each orbit's stabiliser order and which of the
prime-order symmetry classes (tau, rho, phi, rhophi) it contains (up to conjugacy: stabiliser order divisible by
2 or 3). Usage: python3 enum9.py"""
import itertools, json
from pysat.solvers import Cadical153
import gf, gen_tbbb


def main():
    P, cnf, orbs, var = gen_tbbb.build(2, 'none+nf')   # torus normal form: (0,1,1), (1,0,1) in S
    F = P.F
    q = F.q
    nonc = [i for i in range(P.N) if len(orbs) and True]
    vmap = {o[0]: var[o[0]] for o in orbs}
    pts_vars = [(o[0], var[o[0]]) for o in orbs]
    sols = []
    with Cadical153(bootstrap_with=cnf.cl) as s:
        while s.solve():
            m = set(l for l in s.get_model() if l > 0)
            S = frozenset(i for i, v in pts_vars if v in m)
            sols.append(S)
            if len(sols) % 500 == 0:
                print('solutions so far', len(sols), flush=True)
            s.add_clause([-v for i, v in pts_vars if i in S] + [v for i, v in pts_vars if i not in S])
    # group M: torus diag(a,b,1), permutations of coordinates, Frobenius
    elems = []
    perms = list(itertools.permutations(range(3)))
    for a in range(1, q):
        for b in range(1, q):
            for pm in perms:
                for e in range(2):
                    def g(pt, a=a, b=b, pm=pm, e=e):
                        x, y, z = pt
                        v = (F.mul[a][x], F.mul[b][y], z)
                        v = tuple(v[pm[k]] for k in range(3))
                        for _ in range(e):
                            v = tuple(F.frob[c] for c in v)
                        return P.P(v)
                    elems.append([g(pt) for pt in P.pts])
    assert len({tuple(e) for e in elems}) == len(elems)
    seen, orbits = set(), []
    for S in sols:
        if S in seen:
            continue
        orb = {frozenset(e[i] for i in S) for e in elems}
        stab = len(elems) // len(orb)
        seen |= orb
        orbits.append((len(orb), stab, len(orb & set(sols))))
    print(json.dumps({'q': q, 'solutions': len(sols), 'orbits': len(orbits),
                      'orbit_sizes_and_stabilisers': orbits, '|M|': len(elems)}))


if __name__ == '__main__':
    main()
