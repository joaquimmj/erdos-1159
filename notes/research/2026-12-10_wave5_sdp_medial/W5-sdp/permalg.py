import numpy as np
from algebra import structure_constants, Lmats

def apply(perm, T):
    return frozenset(int(perm[t]) for t in T)

class PermAlgebra:
    """Centralizer algebra of an explicit permutation group H (on points) acting on X (list of frozensets of points)."""
    def __init__(self, H, X):
        self.H = H
        self.X = X
        Xset = set(X)
        self.rep_of = {}
        self.trans = {}
        self.reps = []
        for x in X:
            if x in self.rep_of: continue
            r = x
            self.reps.append(r)
            xl = sorted(x)
            for hi in range(len(H)):
                h = H[hi]
                im = apply(h, xl)
                if im not in self.rep_of:
                    self.rep_of[im] = r
                    self.trans[im] = hi  # h maps r -> im
        self.Hinv = np.argsort(H, axis=1)
        # stabilizers and suborbits
        self.sub = {}
        for r in self.reps:
            rl = sorted(r)
            Hr = [h for h in H if apply(h, rl) == r]
            Hr = np.array(Hr)
            lab = {}
            nid = 0
            for y in X:
                if y in lab: continue
                yl = sorted(y)
                if len(yl) == 0:
                    imgs = {y}
                else:
                    imgs = set(frozenset(row.tolist()) for row in Hr[:, yl])
                for im in imgs: lab[im] = nid
                nid += 1
            self.sub[r] = lab
        self.keys = {}
        self.orbitals = []
        for r in self.reps:
            for y in X:
                k = (r, self.sub[r][y])
                if k not in self.keys:
                    self.keys[k] = len(self.orbitals); self.orbitals.append((r, y))
        self.d = len(self.orbitals)
        orbsize = {r: 0 for r in self.reps}
        for x in X: orbsize[self.rep_of[x]] += 1
        cnt = np.zeros(self.d, dtype=np.int64)
        for r in self.reps:
            for y in X:
                cnt[self.label(r, y)] += orbsize[r]
        self.sizes = cnt
        self.P = structure_constants(X, self.orbitals, self.label, self.sizes)
        self.L = Lmats(self.P, self.sizes)

    def label(self, x, y):
        r = self.rep_of[x]
        if x == r:
            return self.keys[(r, self.sub[r][y])]
        hinv = self.Hinv[self.trans[x]]
        return self.keys[(r, self.sub[r][apply(hinv, y)])]
