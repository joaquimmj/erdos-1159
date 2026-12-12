"""Regenerate data/inc64.pkl (points on each line of PG(2,64) in coords64 numbering; ~5 s)."""
import os, pickle, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import coords64 as C
on = C.build_incidence()
assert all(len(o) == 65 for o in on)
pickle.dump(on, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "inc64.pkl"), "wb"))
