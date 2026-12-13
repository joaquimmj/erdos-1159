# PG(2,q) in affine coordinates.  Points: affine (x,y) -> index x*q+y; slope point (m) -> q*q+m (direction of
# y = mx + b); R = (0:1:0) = vertical direction -> q*q+q.  Lines: 'col' x = c (through R), 'ln' y = mx + b
# (through (m)), 'inf' (all q+1 points at infinity).
from gf import GF
class Plane:
    def __init__(self, q):
        self.q = q; F = self.F = GF(q); self.N = q * q + q + 1; self.R = q * q + q
        A, M = F.add, F.mul
        self.cols = [[c * q + y for y in range(q)] for c in range(q)]
        self.lines = {}
        for m in range(q):
            for b in range(q):
                self.lines[(m, b)] = [x * q + A[M[m][x]][b] for x in range(q)] + [q * q + m]
        self.inf = [q * q + m for m in range(q)] + [self.R]
        self.all_lines = [c + [self.R] for c in self.cols] + list(self.lines.values()) + [self.inf]
    def loads(self, S):
        S = set(S); return [sum(1 for i in L if i in S) for L in self.all_lines]
