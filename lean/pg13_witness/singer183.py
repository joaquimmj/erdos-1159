"""Map the PG(2,13) cap-5 witness (results/q13_cap5.txt) to the Singer model Z/183.

F_{13^3} = F_13[a]/(f), f a primitive cubic. Point (x,y,z) of PG(2,13) <-> element x + y a + z a^2 (up to F_13^*).
Point index i in Z/183 <-> g^i with g = a. B = {i : g^i in span(1, a)} is a perfect difference set;
line j = B + j. Any F_13-linear iso preserves incidence, so loads are unchanged.
Usage: python3 -I singer183.py [witness_file]  -> prints B, S, and the load check.
"""
import sys, itertools
p, N = 13, 183

def mul(u, v, f):
    r = [0]*5
    for i in range(3):
        for j in range(3):
            r[i+j] = (r[i+j] + u[i]*v[j]) % p
    for k in (4, 3):  # reduce with a^3 = -(f0 + f1 a + f2 a^2)
        c = r[k]; r[k] = 0
        for t in range(3):
            r[k-3+t] = (r[k-3+t] - c*f[t]) % p
    return r[:3]

def find_primitive():
    for f in itertools.product(range(p), repeat=3):
        if f[0] == 0: continue
        x, seen = [1, 0, 0], None
        order = None
        for e in range(1, p**3):
            x = mul(x, [0, 1, 0], f)
            if x == [1, 0, 0]:
                order = e; break
        if order == p**3 - 1:
            return f
    raise SystemExit("no primitive cubic")

def norm(v):
    for c in v:
        if c % p:
            inv = pow(c, p-2, p); return tuple((x*inv) % p for x in v)
    return None

f = find_primitive()
idx, x = {}, [1, 0, 0]
for i in range(p**3 - 1):
    key = norm(x)
    idx.setdefault(key, i % N)
    x = mul(x, [0, 1, 0], f)
assert len(idx) == N
B = sorted(i for v, i in idx.items() if v[2] == 0)          # span(1, a): third coordinate 0
assert len(B) == p + 1
diffs = sorted((a - b) % N for a in B for b in B if a != b)
assert diffs == list(range(1, N)), "B is not a perfect difference set"

wf = sys.argv[1] if len(sys.argv) > 1 else "results/q13_cap5.txt"
pts = [tuple(int(t) % p for t in line.split()) for line in open(wf) if line.strip() and not line.startswith('#')]
S = sorted(idx[norm(list(v))] for v in pts)
assert len(set(S)) == len(pts)
Bset, Sset = set(B), set(S)
loads = [sum(1 for b in B if (b + j) % N in Sset) for j in range(N)]
print("f =", f)
print("B =", B)
print("S =", S, "|S| =", len(S))
print("loads min/max =", min(loads), max(loads), " histogram =", {k: loads.count(k) for k in sorted(set(loads))})
