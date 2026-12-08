# LP lower bound of x_TRIPLE at level 1 (no TMAX box, root box only), per item: python3 lpmin.py k s t4
import sys, os; os.environ.setdefault('P', '13'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l2bbTg as G
k, s, t4 = map(int, sys.argv[1:4])
t, T, R, rhs, g = G.setup(k, s, t4); L = G.L1(T, R, rhs, g)
lo = [0]*L.n; hi = [s if a[0] else G.N-s for a in T]
q = T.index((0, G.TRIPLE)); b = L.bound(q, lo, hi, 'L')
print(k, s, t4, 't =', t, 'LI =', G.LI, 'min x_TRIPLE >=', b[0] if b else None, ' TMAX=2 box:', 2*t[G.LI-1]//G.MULT, ' TMAX=3 box:', 3*t[G.LI-1]//G.MULT)
