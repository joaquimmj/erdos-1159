"""Build explicit point set from torus family data (p, r, B (dlog exponents of c), V) and write coords."""
import sys, json
from torus_scan import primroot

def build(p, r, B, V, path):
    g = primroot(p)
    pts = []
    for k in B:
        c = pow(g, k, p)
        for a in range(1, p):
            pts.append((a, c*pow(a, r, p) % p, 1))
    verts = [(0, 1, 0), (1, 0, 0), (0, 0, 1)]
    for v, P in zip(V, verts):
        if v: pts.append(P)
    with open(path, 'w') as f:
        f.write(f'# PG(2,{p}) torus family K_r r={r} B={B} V={V} |S|={len(pts)}\n')
        for P in pts: f.write('%d %d %d\n' % P)
    return len(pts)

if __name__ == '__main__':
    data = json.load(open(sys.argv[1])); outdir = sys.argv[2]
    for p, rows in data.items():
        p = int(p)
        caps = [rr for rr in rows if len(rr) > 2 and isinstance(rr[2], int)]
        if not caps: continue
        best = min(caps, key=lambda rr: rr[2])
        r, mx, C, B, V = best[:5]
        n = build(p, r, B, V, f'{outdir}/torus_p{p}_r{r}_C{C}.txt')
        print(p, r, C, n)
