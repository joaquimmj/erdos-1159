"""Enumerate (1..C)-sets of AG(2,q)/PG(2,q) with enum.c; returns numpy array of masks."""
import subprocess, sys, os, numpy as np
from planes import affine_plane, projective_plane
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")

def get(kind, q, C):
    os.makedirs(DATA, exist_ok=True)
    F, P, L, tr = (affine_plane if kind == "AG" else projective_plane)(q)
    fn = os.path.join(DATA, f"{kind}{q}_C{C}.bin")
    if not os.path.exists(fn):
        inp = f"{len(P)} {len(L)} {C}\n" + "\n".join(f"{len(l)} " + " ".join(map(str, sorted(l))) for l in L) + "\n"
        r = subprocess.run(["nice", "-n", "19", os.path.join(HERE, "enum"), fn], input=inp, capture_output=True, text=True, check=True)
    S = np.fromfile(fn, dtype=np.uint64)
    return F, P, L, tr, S

if __name__ == "__main__":
    kind, q, C = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    print(kind, q, C, len(get(kind, q, C)[4]))
