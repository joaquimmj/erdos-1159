import sys
from gf import GF
q, C, shape = map(int, sys.argv[1:4]); F = GF(q)
print(q, C, shape)
for row in F.add: print(*row)
for row in F.mul: print(*row)
