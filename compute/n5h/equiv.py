#!/usr/bin/env python3
"""usage: equiv.py ref_set_file h5_out.txt : how many SOL sets of h5 are AGL(2,13)-images of the reference 22-set
(ref file: 'a,b;a,b;...' on one line)."""
import sys
p = 13; inv = lambda x: pow(x, p-2, p)
A0s = {tuple(map(int, x.split(','))) for x in open(sys.argv[1]).read().strip().split(';') if x}
def mapto(x, y, z):  # affine g with g(x)=(0,0), g(y)=(1,0), g(z)=(0,1)
    a, c = (y[0]-x[0]) % p, (y[1]-x[1]) % p; b, d = (z[0]-x[0]) % p, (z[1]-x[1]) % p
    det = (a*d - b*c) % p
    if not det: return None
    di = inv(det); M = (d*di % p, -b*di % p, -c*di % p, a*di % p)
    return lambda P: ((M[0]*(P[0]-x[0]) + M[1]*(P[1]-x[1])) % p, (M[2]*(P[0]-x[0]) + M[3]*(P[1]-x[1])) % p)
assert {(0, 0), (1, 0), (0, 1)} <= A0s
eq = tot = 0
for ln in open(sys.argv[2]):
    if not ln.startswith('SOL'): continue
    C = [tuple(map(int, x.split(','))) for x in ln.split()[3].split(';') if x]; tot += 1
    eq += any((g := mapto(x, y, z)) and {g(P) for P in C} == A0s for x in C for y in C for z in C if len({x, y, z}) == 3)
print(f'{eq} of {tot} solutions are AGL(2,13)-images of the reference set')
