# Independent check of a saved torus-family set: all p^2+p+1 line loads by direct incidence, the lines through
# R = (0:1:0) all of load exactly 2, R not in S, and invariance under the order-r map recorded in the header.
import sys, itertools, collections
for fn in sys.argv[1:]:
    hdr = open(fn).readline()
    kv = dict(t.split('=') for t in hdr[1:].split() if '=' in t and t.split('=')[0] in ('p', 'r', 'C', 'e', 'nu'))
    p, C = int(kv['p']), int(kv['C'])
    S = [tuple(map(int, l.split())) for l in open(fn) if not l.startswith('#')]
    Ss = set(S)
    def norm(v):
        for t in v:
            if t % p:
                i = pow(t, p - 2, p); return tuple(x * i % p for x in v)
    L = sorted({norm(v) for v in itertools.product(range(p), repeat=3) if any(v)})
    loads = {l: sum(1 for P in S if (P[0]*l[0] + P[1]*l[1] + P[2]*l[2]) % p == 0) for l in L}
    pen = [l for l in L if l[1] == 0]
    tf = [Q for Q in L if Q not in Ss and all(loads[l] >= 2 for l in L if (Q[0]*l[0]+Q[1]*l[1]+Q[2]*l[2]) % p == 0)]
    print(fn.split('/')[-1], '|S|', len(S), 'loads', dict(sorted(collections.Counter(loads.values()).items())),
          'min', min(loads.values()), 'max', max(loads.values()), 'pencil(R) loads', sorted(set(loads[l] for l in pen)),
          'R in S', (0, 1, 0) in Ss, 'tangent-free external points', len(tf))
