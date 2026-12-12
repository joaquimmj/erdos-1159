import sys, math, time
from sdp3 import Model
import direct
p = int(sys.argv[1]); tri = '--tri' in sys.argv
m = Model(p, triple_anchor=tri, verbose=False)
q = p; N = m.N
sm = ((4*q+5) - math.sqrt(24*q+9))/2; sp_ = ((4*q+5) + math.sqrt(24*q+9))/2
one = m.cn([0])
res = []
for s in range(math.ceil(sm), math.floor(sp_)+1):
    # feasibility with N*y1 = s ; objective maximize nothing -> minimize 0; use eq row
    st, v, y = direct.solve(m, obj_vec={}, extra_eq=[{one: N, m.cn([]): -s}])
    D = 2*(s*(q+1)-N) - s*(s-1)/2
    res.append((s, st, D))
    print(p, 's', s, 'D(s)=%.2f' % D, st, flush=True)
