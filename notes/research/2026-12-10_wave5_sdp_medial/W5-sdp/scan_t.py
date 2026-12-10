import sys, math, time
from fractions import Fraction as Fr
from sdp3 import Model
from coupling import coupling, all_types
import direct
args = sys.argv
p = int(args[1]); tri = '--tri' in args; kmax = 4; nosdp = '--nosdp' in args
for a in args:
    if a.startswith('k='): kmax = int(a[2:])
m = Model(p, triple_anchor=tri, verbose=False)
if nosdp: m.psd = []
types = all_types(m, kmax + 1)
q = p; N = m.N
one = m.cn([0]); emp = m.cn([])
L0 = sorted(m.pl.lines[0])
pk = {}
for k in range(1, 5):
    if k <= 3:
        pk[k] = {kk: v * math.comb(q + 1, k) for kk, v in m.excl(L0[:k], L0[k:]).items()}
    else:
        e = {}
        import itertools
        for C in itertools.combinations(L0, 4):
            e = m.add(e, m.term(C))
        pk[k] = e
def tvecs(s):
    out = []
    for t4 in range(0, N + 1):
        # t1+t2+t3 = N - t4 ; t1+2t2+3t3 = s(q+1) - 4 t4 ; t2 + 3 t3 = C(s,2) - 6 t4
        A = N - t4; B = s * (q + 1) - 4 * t4; C = s * (s - 1) // 2 - 6 * t4
        # from first two: t2 + 2 t3 = B - A ; with third: t3 = C - (B - A) ; t2 = (B-A) - 2 t3
        t3 = C - (B - A); t2 = (B - A) - 2 * t3; t1 = A - t2 - t3
        if min(t1, t2, t3) >= 0: out.append((t1, t2, t3, t4))
    return out
sm = ((4*q+5) - math.sqrt(24*q+9))/2; sp_ = ((4*q+5) + math.sqrt(24*q+9))/2
smin = int(args[args.index('--s')+1]) if '--s' in args else math.ceil(sm)
smax = int(args[args.index('--s')+2]) if '--s' in args else math.floor(sp_)
for s in range(smin, smax + 1):
    keys, eqs, _ = coupling(m, s, kmax, types)
    feas = []
    for t in tvecs(s):
        ex = list(eqs) + [{one: N, emp: -s}]
        for k in range(1, 5):
            ex.append(m.add(pk[k], {emp: -Fr(t[k-1], N)}))
        for i in range(1, 5):
            row = {kk: N * kk[2][i] for kk in keys}
            ex.append(m.add({kk: v for kk, v in row.items() if v}, {emp: -(q + 1) * t[i-1]}))
            for j in range(i, 5):
                row = {kk: N * kk[2][i] * kk[2][j] for kk in keys}
                rhs = t[i-1] * t[j-1] + (q * t[i-1] if i == j else 0)
                ex.append(m.add({kk: v for kk, v in row.items() if v}, {emp: -rhs}))
        ex = [{kk: float(v) for kk, v in e.items()} for e in ex]
        st, v, y = direct.solve(m, obj_vec={}, extra_eq=ex, extra_keys=keys)
        ok = st in ('Solved', 'AlmostSolved')
        if ok: feas.append(t)
        if '-v' in args: print('   ', s, t, st, flush=True)
    D = 2*(s*(q+1)-N) - s*(s-1)/2
    print(p, 'k', kmax, 'sdp' if not nosdp else 'lp', 's', s, 'D=%.1f' % D, 'feasible t-vectors', len(feas), 'of', len(tvecs(s)), feas[:3], flush=True)
