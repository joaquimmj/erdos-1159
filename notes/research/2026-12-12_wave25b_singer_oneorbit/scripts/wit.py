import sys, json, numpy as np
sys.path.insert(0, '.')
import scan
def polymul(u, v, p, abc):
    a, b, c = abc; r = [0]*5
    for i in range(3):
        for j in range(3): r[i+j] = (r[i+j] + u[i]*v[j]) % p
    for k in (4, 3):
        t = r[k]; r[k] = 0
        r[k-3] = (r[k-3] + t*a) % p; r[k-2] = (r[k-2] + t*b) % p; r[k-1] = (r[k-1] + t*c) % p
    return r[:3]
def xpow(e, p, abc):
    r = [1, 0, 0]; base = [0, 1, 0]
    while e:
        if e & 1: r = polymul(r, base, p, abc)
        base = polymul(base, base, p, abc); e >>= 1
    return r
def points(p, m, residues):
    scan.getD(p); abc = json.load(open(f'D/abc{p}.json')); N = p*p+p+1; d = N // m
    y = xpow(m, p, abc); pts = []
    for t in residues:
        u = xpow(t, p, abc)
        for k in range(d): pts.append(tuple(u)); u = polymul(u, y, p, abc)
    return pts
if __name__ == '__main__':
    p, m, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    res = sorted(set(int(x) for x in sys.argv[4].split(',')))
    pts = points(p, m, res)
    with open(out, 'w') as f:
        for x in pts: f.write(f'{x[0]} {x[1]} {x[2]}\n')
    print(len(pts))
