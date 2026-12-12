"""Line-intersection spectrum of one coset of the order-57 and order-73 Singer subgroups."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from singer64 import D, N
for step in (73, 57):
    O = set(range(0, N, step))
    spec = {}
    for j in range(N):
        c = sum(1 for d in D if (d + j) % N in O)
        spec[c] = spec.get(c, 0) + 1
    print("subgroup order", N // step, "coset size", len(O), "spectrum", dict(sorted(spec.items())))
