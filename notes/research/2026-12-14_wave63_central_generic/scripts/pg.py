"""Minimal PG(2,q) toolkit for the W63 central_generic memo.
Prime q: own implementation. Prime powers q in {8,9,16,27}: delegates to the
wave-62 Plane class (read-only import) so that the stored wave-32 sets can be read."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
W62 = os.path.join(REPO, 'notes', 'research', '2026-12-13_wave62_c4_direct', 'scripts')
W32DATA = os.path.join(REPO, 'notes', 'research', '2026-12-12_wave32_target_cap4', 'data')

def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** .5) + 1))

def norm(v, p):
    v = [a % p for a in v]
    for i in (2, 1, 0):
        if v[i]:
            inv = pow(v[i], p - 2, p)
            return tuple(a * inv % p for a in v)
    raise ValueError

class PrimePlane:
    def __init__(self, p):
        assert is_prime(p)
        self.q = self.p = p
        P = [(x, y, 1) for x in range(p) for y in range(p)] + [(x, 1, 0) for x in range(p)] + [(1, 0, 0)]
        self.P = P
        self.idx = {v: i for i, v in enumerate(P)}
        self.N = len(P)
        self.lines = []
        for u in P:  # line with dual coordinates u
            self.lines.append([i for i, v in enumerate(P) if (u[0]*v[0] + u[1]*v[1] + u[2]*v[2]) % p == 0])
        self.through = [[] for _ in P]
        for li, L in enumerate(self.lines):
            for i in L:
                self.through[i].append(li)

def plane(q):
    if is_prime(q):
        return PrimePlane(q)
    sys.path.insert(0, W62)
    import common
    return common.Plane(q)

def read_txt(path, PL):
    S = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        S.append(PL.idx[norm([int(t) for t in line.split()], PL.p)])
    return sorted(set(S))

def read_json_sets(q):
    d = json.load(open(os.path.join(W32DATA, 'sets_q%d.json' % q)))
    if isinstance(d, dict):
        d = d.get('sets', list(d.values()))
    return [sorted(x) for x in d]

def loads(PL, S):
    Ss = set(S)
    return [sum(1 for i in L if i in Ss) for L in PL.lines]
