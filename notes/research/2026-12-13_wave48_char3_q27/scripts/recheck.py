"""Re-check SOL lines (W45 encoding) with the independent projective checker; print pencil at R and load range."""
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gf3 import GF
from plane_check import Plane
h = int(sys.argv[1]); F = GF(3, h); q = F.q; PL = Plane(F)
bad = 0; n = 0
for fn in sys.argv[2:]:
    for line in open(fn):
        if not line.startswith("SOL"):
            continue
        d = json.loads(line[4:]); n += 1
        S = [PL.affine(t // q, t % q) if t < q * q else PL.slope(t - q * q) for t in d["pts"]]
        L = PL.loads(S)
        if not (L.min() >= 1 and L.max() <= 4 and PL.R not in S and PL.pencil(S, PL.R) == sorted([2] * q + [d["k"]])):
            bad += 1
print("rechecked", n, "bad", bad)
