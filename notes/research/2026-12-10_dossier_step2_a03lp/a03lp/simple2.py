import re, sys
sys.path.insert(0, 'scratch/dos/a03lp')
from lp import t_from, window, F
def simple(q, s):
    N = q*q+q+1; D = -(s*s-(4*q+5)*s+4*N)//2
    # t linear in t2: check feasibility on fine rational grid + endpoints of linear constraints (1-D LP)
    t0 = t_from(q, s, 0); t1v = t_from(q, s, 1); d = [b - a for a, b in zip(t0, t1v)]
    lo, hi = F(0), F(D)
    cons = [(t0[i], d[i]) for i in range(4)]  # t_i = c + d*x >= 0
    rS = (s - 1) % 3; rO = (s - q - 1) % 3
    wS = {1: (1, F(1, 2)), 2: (F(1, 2), 1)}; 
    if rS: u, v = wS[rS]; cons.append((u*2*t0[1]+v*3*t0[2]-s, u*2*d[1]+v*3*d[2]))
    if rO: u, v = wS[rO]; cons.append((u*(q-1)*t0[1]+v*(q-2)*t0[2]-(N-s), u*(q-1)*d[1]+v*(q-2)*d[2]))
    for c, dd in cons:
        if dd == 0:
            if c < 0: return False
        elif dd > 0: lo = max(lo, -c/dd)
        else: hi = min(hi, -c/dd)
    return lo <= hi
mism = 0
for line in open('base.log'):
    m = re.match(r'(\d+) window (\d+) (\d+) .*infeas s: \[(.*)\]', line)
    q = int(m.group(1)); inf = set(int(v) for v in m.group(4).split(',') if v.strip())
    sinf = set(s for s in window(q) if not simple(q, s))
    if inf != sinf: mism += 1; print(q, 'LP-only', sorted(inf - sinf), 'simple-only', sorted(sinf - inf))
print('mismatches', mism)
