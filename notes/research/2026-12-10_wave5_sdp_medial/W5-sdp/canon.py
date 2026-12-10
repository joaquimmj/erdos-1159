"""Canonical forms of small point sets of PG(2,p) under PGL(3,p)."""
import itertools, numpy as np
from plane import inv_mod_mat

class Canon:
    def __init__(self, pl):
        self.pl = pl
        self.p = pl.p
        self.cache = {}
        p = self.p
        # inverse frame matrices cache per ordered frame computed on the fly

    def _frame_inv(self, f):
        return inv_mod_mat(self.pl.frame_matrix(f), self.p)

    def p1coords(self, T):
        """T collinear points (list); return P^1 coordinates as list of (s,t) w.r.t. basis A=T[0], B=T[1]."""
        pl, p = self.pl, self.p
        A = np.array(pl.P[T[0]]); B = np.array(pl.P[T[1]])
        out = []
        for x in T:
            X = pl.P[x]
            found = None
            for s in range(p):
                for t in range(p):
                    if s == 0 and t == 0: continue
                    if (s > 1 and t == 0) or (s == 0 and t > 1): continue
                    W = tuple(((s * A + t * B) % p).tolist())
                    if pl.norm(W) == X:
                        found = (s, t); break
                if found: break
            out.append(found)
        return out

    def canon_p1(self, U):
        """canonical form of a set of points of P^1 (list of (s,t)) under PGL(2,p): min over ordered triples
        sent to inf,0,1 of sorted affine images (inf encoded as p)."""
        p = self.p
        best = None
        def val(v):
            s, t = v[0] % p, v[1] % p
            if t == 0: return p
            return s * pow(t, p - 2, p) % p
        for (u0, u1, u2) in itertools.permutations(U, 3):
            # Mobius m with m(u0)=inf, m(u1)=0, m(u2)=1: m(x) = [x,u1]/[x,u0] * [u2,u0]/[u2,u1]
            D = lambda a, b: (a[0] * b[1] - a[1] * b[0]) % p
            c = D(u2, u0) * pow(D(u2, u1), p - 2, p) % p
            imgs = []
            for x in U:
                num = D(x, u1) * c % p
                den = D(x, u0)
                imgs.append(p if den == 0 else num * pow(den, p - 2, p) % p)
            key = tuple(sorted(imgs))
            if best is None or key < best: best = key
        return best

    def __call__(self, T):
        T = frozenset(T)
        if T in self.cache: return self.cache[T]
        r = self._compute(sorted(T))
        self.cache[T] = r
        return r

    def _compute(self, T):
        pl = self.pl
        n = len(T)
        if n <= 2: return (n,)
        frames = [f for f in itertools.permutations(T, 4)
                  if all(pl.det3(*t) for t in itertools.combinations(f, 3))] if n >= 4 else []
        if frames:
            best = None
            # avoid recomputing for each permutation: canonical over frames
            for f in frames:
                Mi = self._frame_inv(f)
                V = (pl.Pa[list(T)] @ Mi.T)
                img = tuple(sorted(pl.nv(V).tolist()))
                if best is None or img < best: best = img
            return ('F', n, best)
        # no frame: collinear or line + point
        # find a line containing >= n-1 points
        if n == 3:
            return (3, 'c') if pl.det3(*T) == 0 else (3, 't')
        for extra in [None] + list(T):
            rest = [x for x in T if x != extra]
            if all(pl.det3(rest[0], rest[1], x) == 0 for x in rest[2:]):
                U = self.p1coords(rest)
                return ('L', n, extra is not None, self.canon_p1(U))
        raise RuntimeError('unexpected configuration')
