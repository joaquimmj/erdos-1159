"""Independent check of point sets printed by sat_shape.py twograph (index encoding:
affine (x,y) -> x*p+y, (1:m:0) -> p*p+m, (0:1:0) -> p*p+p).  Uses gf.loads.
Usage: python3 verify_prime_sets.py p 'i1,i2,...'"""
import sys
from gf import GF, summary
p = int(sys.argv[1])
idx = [int(t) for t in sys.argv[2].replace('[', '').replace(']', '').replace(' ', '').split(',') if t]
F = GF(p, 1)
aff = [(i // p, i % p) for i in idx if i < p * p]
inf = [i - p * p for i in idx if p * p <= i < p * p + p]
vert = (p * p + p) in idx
vcounts = [sum(1 for (x, y) in aff if x == c) for c in range(p)]
print(summary(F, aff, inf, vert), "vertical affine counts range:", min(vcounts), max(vcounts))
