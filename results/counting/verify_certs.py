"""Independent exact check of certs.json (stdlib only, does not import ilp_pairs/cert).
For a minimal cap-4 blocking set S of PG(2,13), |S|=s, line spectrum t=(t1..t4), every point P has a type
v(P)=(v1..v4) = numbers of lines through P meeting S in 1,2,3,4 points. Valid identities (double counting):
  #{P in S}=s, #{P notin S}=183-s; sum_P v_i=14 t_i; sum_{P in S} v_i=i t_i;
  sum_P v_i v_j = t_i t_j (i<j); sum_P C(v_i,2) = C(t_i,2)   [two distinct lines meet in exactly one point]
P in S: sum v=14, sum (i-1)v_i = s-1, v1>=1 (minimal => tangent). P notin S: sum v=14, sum i v_i = s.
Case k: every P in S has v4<=k and some has v4=k.
A certificate (y,z) proves that the type counts x>=0 cannot exist: sum_rows y_row*(row of type) + z*[type in S, v4=k] <= 0
for every type, while y.rhs + z > 0."""
import json, itertools
from fractions import Fraction as F
import os, sys
p = int(sys.argv[1]) if len(sys.argv) > 1 else 13; N = p*p+p+1

def ttypes(s, inS):
    out = []
    for v in itertools.product(range(p+2), repeat=4):
        if sum(v) != p+1: continue
        if inS and v[0] >= 1 and sum(i*v[i] for i in range(4)) == s-1: out.append((1, v))
        if not inS and sum((i+1)*v[i] for i in range(4)) == s: out.append((0, v))
    return out

def rows_of(s, t, inS, v):
    R = [inS, 1-inS]
    for i in range(4): R += [v[i], v[i]*inS]
    for i in range(4):
        for j in range(i, 4): R.append(v[i]*(v[i]-1)//2 if i == j else v[i]*v[j])
    return R

def rhs(s, t):
    R = [s, N-s]
    for i in range(4): R += [(p+1)*t[i], (i+1)*t[i]]
    for i in range(4):
        for j in range(i, 4): R.append(t[i]*(t[i]-1)//2 if i == j else t[i]*t[j])
    return R

def check(c):
    s, t, k = c['s'], tuple(c['t']), c['k']
    # t must satisfy the standard equations (else not a real spectrum anyway)
    assert sum(t) == N and sum((i+1)*t[i] for i in range(4)) == (p+1)*s and sum((i+1)*i*t[i] for i in range(4)) == s*(s-1)
    y = [F(a) for a in c['y']]; z = F(c['z'])
    assert z >= 0
    T = ttypes(s, True) + ttypes(s, False)
    if k is not None: T = [(b, v) for b, v in T if not (b and v[3] > k)]
    for b, v in T:
        w = sum(a*r for a, r in zip(y, rows_of(s, t, b, v))) + (z if (k is not None and b and v[3] == k) else 0)
        if w > 0: return False
    return sum(a*r for a, r in zip(y, rhs(s, t))) + z > 0

certs = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'certs_p{p}.json')))
ok = {(c['s'], tuple(c['t']), c['k']) for c in certs if check(c)}
assert len(ok) == len(certs), 'a certificate failed'
print(len(certs), 'certificates verified exactly')
def tv(s):
    for t4 in range(N+1):
        for t3 in range(N+1):
            r = s*(s-1) - 6*t3 - 12*t4
            if r < 0 or r % 2: continue
            t2 = r//2; t1 = (p+1)*s - 2*t2 - 3*t3 - 4*t4
            if t1 >= 0 and t1+t2+t3+t4 == N: yield (t1, t2, t3, t4)
cases = [tuple(int(w[2:]) for w in l.split()[:2]) for l in os.popen(f'python3 {os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src", "gen_cube.py")} {p} --list') if l.startswith('k=')]
alive = []
for k, s in cases:
    rest = [t[3] for t in tv(s) if 4*t[3] <= k*s and (s, t, None) not in ok and (s, t, k) not in ok]
    print(f'k={k} s={s}:', 'EXCLUDED' if not rest else f'open, t4 in {rest}')
    if rest: alive.append((k, s))
print(len(alive), 'cases remain open of', len(cases), ';', len(cases)-len(alive), 'excluded by exact certificates')
