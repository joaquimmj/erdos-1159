"""Conjugacy classes of PGL(3,q) (q<=5) acting on points; Fix(g) = #g-invariant (1..C)-sets
for every class; checks Burnside integrality and the congruences N == Fix(<g>) mod r for g of
r-power order.  Usage: burnside.py q C N  (N = exact total from ./count)."""
import sys, subprocess, os, collections
from plane import plane, perm_of, field

q = int(sys.argv[1]); C = int(sys.argv[2]); N = int(sys.argv[3])
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
P, lines, idx, A, M = plane(q)
n = len(P)

def elem(i, j, a):
    g = [[1 if r == c else 0 for c in range(3)] for r in range(3)]
    g[i][j] = a
    return g
gens = []
prim = {2: 1, 3: 2, 4: 2, 5: 2, 7: 3}[q]   # generator of F_q^*
gens.append(perm_of([[prim, 0, 0], [0, 1, 0], [0, 0, 1]], q, P, idx, A, M))
for i in range(3):
    for j in range(3):
        if i != j:
            for a in ([1, 2] if q == 4 else [1]):
                gens.append(perm_of(elem(i, j, a), q, P, idx, A, M))
gens = list({tuple(g) for g in gens})

def mul(a, b):  # apply b then a
    return tuple(a[b[i]] for i in range(n))
def inv(a):
    r = [0] * n
    for i, x in enumerate(a): r[x] = i
    return tuple(r)

e = tuple(range(n))
G = {e}; fr = [e]
while fr:
    nf = []
    for h in fr:
        for g in gens:
            c = mul(g, h)
            if c not in G: G.add(c); nf.append(c)
    fr = nf
G = list(G)
order_G = len(G)
ginv = [inv(g) for g in gens]
seen = set(); classes = []
for g in G:
    if g in seen: continue
    cl = {g}; fr = [g]
    while fr:
        nf = []
        for h in fr:
            for s, si in zip(gens, ginv):
                c = mul(s, mul(h, si))
                if c not in cl: cl.add(c); nf.append(c)
        fr = nf
    seen |= cl
    classes.append((g, len(cl)))

def cycles(g):
    sn = [False] * n; cs = []
    for i in range(n):
        if not sn[i]:
            c = []; j = i
            while not sn[j]: sn[j] = True; c.append(j); j = g[j]
            cs.append(c)
    return cs
def eorder(g):
    k = 1; h = g
    while h != e: h = mul(g, h); k += 1
    return k

inc = os.path.join(DATA, f"pg{q}.inc")
def fix(g):
    cs = cycles(g)
    # order blocks: greedy by line completion
    lines_of = [[] for _ in range(n)]
    for li, l in enumerate(lines):
        for p in l: lines_of[p].append(li)
    rem = [len(l) for l in lines]; order = []; used = [False] * len(cs)
    for _ in cs:
        best = None
        for bi, c in enumerate(cs):
            if used[bi]: continue
            key = min(rem[l] - sum(1 for p in c if p in lines[l]) for p in c for l in lines_of[p])
            if best is None or key < best[0]: best = (key, bi)
        used[best[1]] = True; order.append(cs[best[1]])
        for p in cs[best[1]]:
            for l in lines_of[p]: rem[l] -= 1
    fn = os.path.join(DATA, f"tmp_blk_{q}_{C}")
    with open(fn, "w") as f:
        f.write(f"{len(order)}\n")
        for c in order: f.write(f"{len(c)} " + " ".join(map(str, c)) + "\n")
    out = subprocess.run([os.path.join(HERE, "count"), inc, str(C), fn], capture_output=True, text=True).stdout
    return int(out.split()[1])

def factor(m):
    f = {}; d = 2
    while d * d <= m:
        while m % d == 0: f[d] = f.get(d, 0) + 1; m //= d
        d += 1
    if m > 1: f[m] = f.get(m, 0) + 1
    return f

print(f"q={q} C={C} |PGL|={order_G} N={N}  factor(N)={factor(N) if N else 0}")
tot = 0; bad = 0
for g, sz in sorted(classes, key=lambda t: (eorder(t[0]), -t[1])):
    o = eorder(g)
    F = N if g == e else fix(g)
    tot += sz * F
    ct = collections.Counter(len(c) for c in cycles(g))
    of = factor(o)
    note = ""
    if len(of) == 1:
        r = list(of)[0]
        ok = (N - F) % r == 0
        note = f"N-Fix mod {r} = {(N - F) % r} {'OK' if ok else 'FAIL'}"
        if not ok: bad += 1
    print(f"  ord {o:3d} |cl| {sz:6d} cycles {dict(sorted(ct.items()))} Fix {F}  {note}")
print(f"  #orbits = {tot}/{order_G} = {tot / order_G}  integral={tot % order_G == 0}  congruence failures={bad}")
