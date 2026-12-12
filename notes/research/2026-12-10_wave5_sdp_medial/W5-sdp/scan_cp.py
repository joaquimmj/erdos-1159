import sys, math, time
from sdp3 import Model
from coupling import coupling, all_types
import direct
p = int(sys.argv[1]); tri = '--tri' in sys.argv; kmax = 4
for a in sys.argv:
    if a.startswith('k='): kmax = int(a[2:])
nosdp = '--nosdp' in sys.argv
m = Model(p, triple_anchor=tri, verbose=False)
if nosdp: m.psd = []
types = all_types(m, kmax + 1)
q = p; N = m.N
sm = ((4*q+5) - math.sqrt(24*q+9))/2; sp_ = ((4*q+5) + math.sqrt(24*q+9))/2
one = m.cn([0])
for s in range(math.ceil(sm), math.floor(sp_)+1):
    keys, eqs, _ = coupling(m, s, kmax, types)
    st, v, y = direct.solve(m, obj_vec={}, extra_eq=eqs + [{one: N, m.cn([]): -s}], extra_keys=keys)
    D = 2*(s*(q+1)-N) - s*(s-1)/2
    print(p, 'k', kmax, 's', s, 'D(s)=%.2f' % D, st, flush=True)
