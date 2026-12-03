# Independent referee check of Farkas certificates (stdlib only). Usage: python3 -I mycheck.py p certs.json
import sys, json, random
from fractions import Fraction as F
p = int(sys.argv[1]); N = p*p+p+1; C = 4

# --- 1. plane, and test the row identities on random sets (generic sizes 0..p+1) ---
pts = []
for a in range(p):
    for b in range(p): pts.append((a, b, 1))
for a in range(p): pts.append((a, 1, 0))
pts.append((1, 0, 0))
assert len(pts) == N
lines = [[i for i, P in enumerate(pts) if sum(x*y for x, y in zip(L, P)) % p == 0] for L in pts]
assert all(len(L) == p+1 for L in lines)
thru = [[l for l in range(N) if i in lines[l]] for i in range(N)]

def labelled_rows(inS, v):
    # v indexed by intersection size 1..4 -> v[1..4]; row order must match the certificate format
    R = [inS, 1-inS]
    for i in range(1, 5): R += [v[i], v[i]*inS]
    for i in range(1, 5):
        for j in range(i, 5): R.append(v[i]*(v[i]-1)//2 if i == j else v[i]*v[j])
    return R
def labelled_rhs(s, t):
    R = [s, N-s]
    for i in range(1, 5): R += [(p+1)*t[i], i*t[i]]
    for i in range(1, 5):
        for j in range(i, 5): R.append(t[i]*(t[i]-1)//2 if i == j else t[i]*t[j])
    return R

for trial in range(30):
    S = set(random.sample(range(N), random.randint(5, 60)))
    m = [len(S.intersection(L)) for L in lines]
    t = [m.count(i) for i in range(p+2)]
    tot = [0]*len(labelled_rhs(len(S), t))
    for P in range(N):
        v = [0]*(p+2)
        for l in thru[P]: v[m[l]] += 1
        R = labelled_rows(1 if P in S else 0, v)
        tot = [a+b for a, b in zip(tot, R)]
    assert tot == labelled_rhs(len(S), t), trial
print('row identities hold on 30 random sets')

# --- 2. types, enumerated by nested loops (different method from theirs) ---
def types(s):
    T = []
    for v1 in range(p+2):
        for v2 in range(p+2-v1):
            for v3 in range(p+2-v1-v2):
                v4 = p+1-v1-v2-v3
                v = [None, v1, v2, v3, v4]
                if v1 >= 1 and v2 + 2*v3 + 3*v4 == s-1: T.append((1, v))
                if v1 + 2*v2 + 3*v3 + 4*v4 == s: T.append((0, v))
    return T

def tvecs(s):
    out = []
    for t4 in range(N+1):
        for t3 in range(N+1-t4):
            for t2 in range(N+1-t4-t3):
                t1 = N-t2-t3-t4
                if t1+2*t2+3*t3+4*t4 == (p+1)*s and 2*t2+6*t3+12*t4 == s*(s-1): out.append((t1, t2, t3, t4))
    return out

certs = json.load(open(sys.argv[2]))
good = set()
for c in certs:
    s, t, k = c['s'], tuple(c['t']), c['k']
    assert t in tvecs(s)
    y = [F(a) for a in c['y']]; z = F(c['z']); assert z >= 0
    tt = [None] + list(t)
    rhs = labelled_rhs(s, tt); assert len(y) == len(rhs)
    ok = True
    for b, v in types(s):
        if k is not None and b and v[4] > k: continue
        w = sum(a*r for a, r in zip(y, labelled_rows(b, v))) + (z if (k is not None and b and v[4] == k) else 0)
        if w > 0: ok = False; break
    if ok and sum(a*r for a, r in zip(y, rhs)) + z > 0: good.add((s, t, k))
    else: print('BAD cert', s, t, k)
print(len(good), 'of', len(certs), 'certificates verified')

# --- 3. cases, recomputed from scratch ---
alive = 0; ncase = 0
for s in range(1, N+1):
    TV = tvecs(s)
    if not TV: continue
    for k in range(1, p+1):
        if not (1+3*k <= s <= 1+3*k+2*(p-k)): continue
        win = [t for t in TV if 4*t[3] <= k*s]
        if not win: continue
        ncase += 1
        rest = [t[3] for t in win if (s, t, None) not in good and (s, t, k) not in good]
        print(f'k={k} s={s}', 'EXCLUDED' if not rest else f'open t4={sorted(set(rest))}')
        alive += bool(rest)
print(ncase, 'cases,', alive, 'open,', ncase-alive, 'excluded')
