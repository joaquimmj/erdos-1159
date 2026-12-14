"""Which Hesse-group collineations fix the p = 103 witness?  E[3]-translations of every Hesse
member are (x:y:z) -> (y:z:x) and (x : w y : w^2 z) (w a primitive cube root of 1); inversion
about the flex (1:-1:0) is (x:y:z) -> (y:x:z).  Usage: python3 symmetry_p103.py"""
from pg import *
p = 103
S = set(read_set(os.path.join(REPO, 'notes/research/2026-12-11_sweep_p41_151/witnesses/p103_K7.txt'), p))
w = next(x for x in range(2, p) if pow(x, 3, p) == 1)
maps = {'cyc (y:z:x)': lambda v: (v[1], v[2], v[0]),
        'diag (x:wy:w^2z)': lambda v: (v[0], w * v[1], w * w * v[2]),
        'inv (y:x:z)': lambda v: (v[1], v[0], v[2])}
for k, f in maps.items():
    img = {norm(f(v), p) for v in S}
    print('%-18s fixes S: %s  (|S n f(S)| = %d of %d)' % (k, img == S, len(img & S), len(S)))
