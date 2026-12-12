#!/usr/bin/env python3
"""Positive control at q = 7 (s = 16, s = 1 mod 3 != q+1 = 2 mod 3: the OUTSIDE condition of the mod-3 lemma applies):
put the known cap-4 set of PG(2,7) into dcnf normal form for many frames, write each augmented variant, and check that
the model (points + d_l = [load in {2,3}] + totalizer extension found by a SAT call with the points fixed) satisfies it."""
import sys, itertools, subprocess
sys.path.insert(0, 'scratch/dos/constraints')
import gen_aug
p = 7
S = [tuple(map(int, l.split())) for l in open('/home/user/erdos-1159/results/q7_cap4.txt') if l[0].isdigit()]
def norm(v):
    for x in v:
        if x % p:
            inv = pow(x, -1, p); return tuple(y * inv % p for y in v)
pts = sorted({norm(v) for v in itertools.product(range(p), repeat=3) if any(v)})
cross = lambda a, b: norm(((a[1]*b[2]-a[2]*b[1]) % p, (a[2]*b[0]-a[0]*b[2]) % p, (a[0]*b[1]-a[1]*b[0]) % p))
S = {norm(v) for v in S}
lines = sorted({cross(a, b) for a in pts for b in pts if a != b})
on = lambda P, L: sum(x*y for x, y in zip(P, L)) % p == 0
load = {L: sum(on(P, L) for P in S) for L in lines}
assert len(S) == 16 and all(1 <= v <= 4 for v in load.values())
def det(m): return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])) % p
def inv3(m):
    d = pow(det(m), -1, p)
    c = [[((m[(j+1)%3][(i+1)%3]*m[(j+2)%3][(i+2)%3]-m[(j+1)%3][(i+2)%3]*m[(j+2)%3][(i+1)%3]) * d) % p for j in range(3)] for i in range(3)]
    return c
def apply(m, v): return norm(tuple(sum(m[i][j]*v[j] for j in range(3)) % p for i in range(3)))
K = sys.argv[1] if len(sys.argv) > 1 else 'scratch/tools/kissat/build/kissat'
n = 0; bad = 0
for P0 in sorted(S):
    thr = [L for L in lines if on(P0, L)]
    tang = [L for L in thr if load[L] == 1]; four = [L for L in thr if load[L] == 4]
    for L0, L1, L2 in itertools.product(tang, four, four):
        if L1 == L2: continue
        for Q1 in sorted(P for P in S if on(P, L1) and P != P0):
            for M1 in [L for L in lines if on(Q1, L) and load[L] == 1 and not on(P0, L)]:
                A = cross(L0, M1); B = cross(L2, M1)
                # map columns: (1,0,0)<-Q1, (0,1,0)<-A, (0,0,1)<-P0, (1,1,0)<-B : solve Q1 a + A b + P0 c ~ B
                Mc = [[Q1[i], A[i], P0[i]] for i in range(3)]
                if det(Mc) == 0: continue
                co = [sum(inv3(Mc)[i][j]*B[j] for j in range(3)) % p for i in range(3)]
                if 0 in co[:2]: continue
                for R in sorted(P for P in S if on(P, L1) and P not in (P0, Q1)):
                    # inverse map with column scaling; then fix lambda on the z coordinate so R -> (1,0,1)
                    Mm = [[Q1[i]*co[0] % p, A[i]*co[1] % p, P0[i] % p] for i in range(3)]
                    Fi = inv3(Mm)
                    r = apply(Fi, R)
                    if r[1] != 0 or r[0] == 0 or r[2] == 0: continue
                    lam = r[0] * pow(r[2], -1, p) % p  # scale z by lam: (1,0,r2/r0) -> (1,0,1)
                    F = [[Fi[0][j] for j in range(3)], [Fi[1][j] for j in range(3)], [Fi[2][j]*lam % p for j in range(3)]]
                    T = {apply(F, P) for P in S}
                    assert (0, 0, 1) in T and (1, 0, 0) in T and (1, 0, 1) in T
                    if (0, 1, 0) in T: continue
                    # columns through P0: line y = mu x, points (1,mu,z)
                    c = [sum(1 for z in range(p) if (1, mu, z) in T) for mu in range(p)]
                    if c[0] != 3 or c[1] != 3: continue
                    if any((0, 1, b) in T for b in range(p)): continue
                    if any((1, mu, 0) in T for mu in range(1, p)): continue
                    ts = [z for z in range(2, p) if (1, 0, z) in T]
                    Z = [z for z in range(1, p) if (1, 1, z) in T]
                    M = [mu for mu in range(2, p) if c[mu] == 3]; Tt = [mu for mu in range(2, p) if c[mu] == 0]
                    B2 = [mu for mu in range(2, p) if c[mu] == 1]; B3 = [mu for mu in range(2, p) if c[mu] == 2]
                    k = len(M) + 2; v1, v2, v3 = len(Tt) + 1, len(B2), len(B3)
                    j = lambda L: ','.join(map(str, L)) or '-'
                    args = (p, k, 16, f'{v1},{v2},{v3}', j(M), j(Tt), j(B2), j(B3), str(ts[0]), j(Z))
                    model = {mu * p + z + 1 for mu in range(p) for z in range(p) if (1, mu, z) in T}
                    for var in ('defs', 'a', 'b', 'ab'):
                        txt, info = gen_aug.build(var, *args)
                        units = ''.join(f'{v} 0\n' if v in model else f'-{v} 0\n' for v in range(1, p * p + 1))
                        hdr, rest = txt.split('\n', 2)[1], txt.split('\n', 2)[2]
                        nv, nc = int(hdr.split()[2]), int(hdr.split()[3])
                        f = 'scratch/dos/constraints/klein/q7.cnf'
                        open(f, 'w').write(f'p cnf {nv} {nc + p*p}\n' + rest + units)
                        out = subprocess.run([K, '-q', f], capture_output=True, text=True).stdout
                        ok = 's SATISFIABLE' in out
                        n += 1; bad += not ok
                        if not ok: print('FAIL', var, args, info)
                    if n >= 4 * 40:
                        print(f'q7 control: {n} (frame, variant) instances with the witness fixed, {bad} failures; last info {info}')
                        sys.exit(0)
print(f'q7 control: {n} instances, {bad} failures')
