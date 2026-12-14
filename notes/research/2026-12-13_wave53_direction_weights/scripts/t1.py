import time, sys
sys.path.insert(0, '.')
from ff import GF
from geom import from_proj, cap
from weights import Instance, dmin_sep, dmin_hom
F = GF(11)
pts = [tuple(map(int, l.split())) for l in open('../../../../results/q11_cap4.txt') if l.strip() and not l.startswith('#')]
S = from_proj(F, pts); print(cap(F, S), len(S[0]), len(S[1]))
I = Instance(F, S)
t = time.time(); ds = dmin_sep(I); print('sep', ds, time.time() - t)
t = time.time(); print('hom', dmin_hom(I, start=ds), time.time() - t)
for D in range(0, 12): print(D, I.solve(D,'hom')[:2], I.solve(D,'sep')[:2])
