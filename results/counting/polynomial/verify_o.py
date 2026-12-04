"""Independent exact checker (stdlib only, Fraction; does not import lp_o / geom) for the certificates of results/counting/polynomial.
Setting: S minimal cap-4 blocking set of PG(2,p), |S| = s, spectrum t = (t1..t4), case k = max_{P in S} v4(P).
Point type v(P) = (v1..v4). Columns: S-types (sum v = p+1, v2+2v3+3v4 = s-1, v1 >= 1, v4 <= k, and the per-point
conditions below) and outside types (sum v = p+1, v1+2v2+3v3+4v4 = s).
Per-point conditions (NOTE.md):
  Lemma P, e = s-p-1:  v2+v3+v4 <= e+1;  v3+v4 <= e (p does not divide e) else (v3+v4 <= e-1 or v2 = 0);
                       v4 <= e-1 (p does not divide e(e-1)) else (v4 <= e-2 or v3 = 0).
  Lemma Delta_1 (if 0 <= s-1-p <= p-2 and s < 3p+1):  v1 >= beta_1.
Aggregated (Delta_w, w = 2,3,4, if 0 <= s-w-p <= p-2 and s < 3p+3-2w):  sum_{P in S} v_w(P) v1(P) >= t_w beta_w,
  beta_w = t3 + 2 t4 + (w-1)(w-2) - w (s-p-2) - (s-w-p)(s-w-p-1).
Equalities (E0)-(E2): counts of S / outside points, sum_P v_i = (p+1) t_i, sum_{P in S} v_i = i t_i,
  sum_P v_i v_j = t_i t_j (i<j), sum_P C(v_i,2) = C(t_i,2).
Certificate: y (equalities), lam_k >= 0 (row [P in S, v4 = k] >= 1), lam_Dw >= 0.  Checked: for every column
  y.col + lam_k [col in S, v4=k] + sum_w lam_Dw v_w v1 [col in S] <= 0, and y.rhs + lam_k + sum_w lam_Dw t_w beta_w > 0.
usage: python3 verify_o.py p   (reads certs_o_p{p}.json here and the repo's results/counting/certs_p{p}.json)"""
import sys, os, json
from fractions import Fraction as Fr

p = int(sys.argv[1]); N = p*p + p + 1
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../..'))

def compositions(total, parts):
    if parts == 1: yield (total,); return
    for a in range(total + 1):
        for rest in compositions(total - a, parts - 1): yield (a,) + rest

def applies(s, w):
    e = s - w - p
    return e >= 0 and e <= p - 2 and s + 2*w < 3*p + 3

def beta(s, t, w):
    e = s - w - p
    return t[2] + 2*t[3] + (w - 1)*(w - 2) - w*(s - p - 2) - e*(e - 1)

def point_ok(s, t, v, new):
    v1, v2, v3, v4 = v
    if not new: return True
    e = s - p - 1
    if v2 + v3 + v4 > e + 1: return False
    if e % p != 0 and v3 + v4 > e: return False
    if e % p == 0 and not (v3 + v4 <= e - 1 or v2 == 0): return False
    if (e*(e - 1)) % p != 0 and v4 > e - 1: return False
    if (e*(e - 1)) % p == 0 and not (v4 <= e - 2 or v3 == 0): return False
    if applies(s, 1) and v1 < beta(s, t, 1): return False
    return True

def columns(s, t, k, new):
    cols = []
    for v in compositions(p + 1, 4):
        if v[1] + 2*v[2] + 3*v[3] == s - 1 and v[0] >= 1 and v[3] <= k and point_ok(s, t, v, new): cols.append((1, v))
        if v[0] + 2*v[1] + 3*v[2] + 4*v[3] == s: cols.append((0, v))
    return cols

def eq_rows(b, v):
    r = [b, 1 - b]
    for i in range(4): r += [v[i], b*v[i]]
    for i in range(4):
        for j in range(i, 4): r.append(v[i]*(v[i] - 1)//2 if i == j else v[i]*v[j])
    return r

def eq_rhs(s, t):
    r = [s, N - s]
    for i in range(4): r += [(p + 1)*t[i], (i + 1)*t[i]]
    for i in range(4):
        for j in range(i, 4): r.append(t[i]*(t[i] - 1)//2 if i == j else t[i]*t[j])
    return r

def check(c, new):
    s, t, k = c['s'], tuple(c['t']), c['k']
    assert sum(t) == N and sum((i+1)*t[i] for i in range(4)) == (p+1)*s and sum(i*(i+1)*t[i] for i in range(4)) == s*(s-1)
    y = [Fr(a) for a in c['y']]
    lam = {a: Fr(b) for a, b in c.get('lam', {}).items()}
    if 'z' in c: lam['k'] = Fr(c['z'])
    assert all(b >= 0 for b in lam.values())
    if k is None: assert lam.get('k', 0) == 0
    for name in lam:
        if name.startswith('D'): assert new and applies(s, int(name[1:])) and lam[name] >= 0
    for b, v in columns(s, t, k if k is not None else p + 1, new):
        wv = sum(a*r for a, r in zip(y, eq_rows(b, v)))
        if k is not None and b and v[3] == k: wv += lam.get('k', 0)
        if b: wv += sum(lam.get(f'D{w}', 0)*v[w - 1]*v[0] for w in (2, 3, 4))
        if wv > 0: return False
    val = sum(a*r for a, r in zip(y, eq_rhs(s, t))) + lam.get('k', 0)
    val += sum(lam.get(f'D{w}', 0)*t[w - 1]*beta(s, t, w) for w in (2, 3, 4))
    return val > 0

def main():
    old = json.load(open(f'{REPO}/results/counting/certs_p{p}.json'))
    mine = json.load(open(f'{HERE}/certs_o_p{p}.json'))
    assert all(check(c, False) for c in old), 'old certificate failed'
    assert all(check(c, True) for c in mine), 'new certificate failed'
    print(f'p={p}: {len(old)} level-1 certificates of results/counting and {len(mine)} certificates of results/counting/polynomial verified exactly')
    killed_old = {(c['s'], tuple(c['t']), c['k']) for c in old}
    killed_new = {(c['s'], tuple(c['t']), c['k']) for c in mine}

    def spectra(s):
        for t4 in range(N + 1):
            for t3 in range(N + 1):
                r = s*(s - 1) - 6*t3 - 12*t4
                if r < 0 or r % 2: continue
                t2 = r//2; t1 = (p + 1)*s - 2*t2 - 3*t3 - 4*t4
                if t1 >= 0 and t1 + t2 + t3 + t4 == N: yield (t1, t2, t3, t4)

    cases = [tuple(int(x[2:]) for x in l.split()[:2]) for l in os.popen(f'python3 {REPO}/src/gen_cube.py {p} --list') if l.startswith('k=')]
    alive = 0
    for k, s in cases:
        before = [t[3] for t in spectra(s) if 4*t[3] <= k*s and (s, t, None) not in killed_old and (s, t, k) not in killed_old]
        after = [t4 for t4 in before if not any((s, t, k) in killed_new for t in spectra(s) if t[3] == t4)]
        if before != after or not before:
            print(f'k={k} s={s}: t4 {before} -> {after}' + ('  EXCLUDED' if not after else '') + ('  (already excluded)' if not before else ''))
        alive += bool(after)
    print(f'{alive} of {len(cases)} cases remain open (cases not listed are unchanged)')

if __name__ == '__main__':
    main()
