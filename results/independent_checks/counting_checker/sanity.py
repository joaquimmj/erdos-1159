# run after mycheck's definitions: python3 -I sanity.py p certs setfile
import sys, runpy
p, certf, setf = sys.argv[1], sys.argv[2], sys.argv[3]
sys.argv = ['x', p, certf]
g = runpy.run_path('mycheck.py')
pts, lines, N, good = g['pts'], g['lines'], g['N'], g['good']; p = int(p)
def nrm(v):
    v = [x % p for x in v]
    for i in (2, 1, 0):
        if v[i]: inv = pow(v[i], -1, p); return tuple(x*inv % p for x in v)
idx = {P: i for i, P in enumerate(pts)}
S = {idx[nrm(list(map(int, l.split())))] for l in open(setf) if l.strip() and not l.startswith('#')}
m = [len(S.intersection(L)) for L in lines]
assert min(m) >= 1 and max(m) <= 4
# reduce to a minimal subset greedily (still cap-4 blocking)
for P in sorted(S):
    T = S - {P}
    if all(len(T.intersection(L)) >= 1 for L in lines): S = T
m = [len(S.intersection(L)) for L in lines]
t = tuple(m.count(i) for i in (1, 2, 3, 4)); s = len(S)
k = max(sum(1 for L in range(N) if P in lines[L] and m[L] == 4) for P in S)
print('real set: s', s, 't', t, 'k', k, 'excluded?', (s, t, None) in good or (s, t, k) in good)
