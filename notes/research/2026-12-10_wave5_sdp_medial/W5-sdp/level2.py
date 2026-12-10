import itertools, numpy as np, pickle, sys, time
from plane import Plane, Typer, stabilizer_perms, inv_mod_mat, is_frame
from algebra import structure_constants, Lmats

def find_frame_ext(pl, S):
    f = list(S)
    for c in range(pl.N):
        if len(f) == 4: break
        if c in f: continue
        trial = f + [c]
        if all(pl.det3(*t) for t in itertools.combinations(trial, 3)): f.append(c)
    return f

def transporter(pl, src_frame, dst_frame):
    M = (pl.frame_matrix(dst_frame) @ inv_mod_mat(pl.frame_matrix(src_frame), pl.p)) % pl.p
    return pl.perm_of_matrix(M)

def apply(perm, T):
    return frozenset(int(perm[t]) for t in T)

class Level2:
    """G = PGL(3,p) acting on X = {empty} u P u P2."""
    def __init__(self, p, verbose=True):
        t0 = time.time()
        self.pl = pl = Plane(p)
        self.ty = Typer(pl)
        N = pl.N
        self.X = [frozenset()] + [frozenset([u]) for u in range(N)] + \
                 [frozenset(c) for c in itertools.combinations(range(N), 2)]
        a, b = 0, 1
        self.rep2 = frozenset([a, b])
        base = find_frame_ext(pl, [a, b])
        self.base = base
        # transporters for pairs
        self.trans = {}
        for (u, v) in itertools.combinations(range(N), 2):
            f = find_frame_ext(pl, [u, v])
            self.trans[frozenset([u, v])] = transporter(pl, f, base)
        # stabilizer of {a,b}
        self.Gab = stabilizer_perms(pl, [a, b])
        if verbose: print('p', p, '|G_ab|', len(self.Gab), 'expected', self.order() // (N * (N - 1) // 2), time.time() - t0)
        # orbits of G_ab on X
        self.orb_ab = {}
        nid = 0
        for w in self.X:
            if w in self.orb_ab: continue
            wl = sorted(w)
            if len(wl) == 0:
                imgs = [w]
            else:
                cols = self.Gab[:, wl]
                imgs = set(frozenset(r.tolist()) for r in cols)
            for im in imgs: self.orb_ab[im] = nid
            nid += 1
        self.n_ab = nid
        # build orbital keys
        self.keys = {}
        self.reps = []
        for x in [frozenset(), frozenset([a]), self.rep2]:
            for y in self.X:
                k = self.key(x, y)
                if k not in self.keys:
                    self.keys[k] = len(self.reps); self.reps.append((x, y))
        self.d = len(self.reps)
        # orbital sizes
        orbsize = {0: 1, 1: N, 2: N * (N - 1) // 2}
        cnt = np.zeros(self.d, dtype=np.int64)
        for x in [frozenset(), frozenset([a]), self.rep2]:
            for y in self.X:
                cnt[self.label(x, y)] += orbsize[len(x)]
        self.sizes = cnt
        if verbose: print('d =', self.d, time.time() - t0)
        self.P = structure_constants(self.X, self.reps, self.label, self.sizes)
        self.L = Lmats(self.P, self.sizes)
        self.types = [self.ty(x | y) for (x, y) in self.reps]
        if verbose: print('done', time.time() - t0)

    def order(self):
        p = self.pl.p
        return p ** 3 * (p ** 2 - 1) * (p ** 3 - 1)

    def key(self, x, y):
        pl = self.pl
        if len(x) == 0:
            return ('E', len(y))
        if len(x) == 1:
            (u,) = tuple(x)
            if len(y) == 0: return ('P', 0)
            if len(y) == 1: return ('P', 1, u in y)
            if u in y: return ('P', 2, 'in')
            v, w = tuple(y)
            return ('P', 2, 'col' if pl.det3(u, v, w) == 0 else 'tri')
        g = self.trans[x]
        return ('Q', self.orb_ab[apply(g, y)])

    def label(self, x, y):
        return self.keys[self.key(x, y)]
