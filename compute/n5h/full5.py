import sys
from gen import build
p = 13
Q = [(0, 0), (1, 0), (0, 1)]; T = [(1, 1), (1, 3), (1, 6), (1, 9), (1, 11)]
n, cl, var = build(p, Q, T, mom='--mom' in sys.argv)
sys.stdout.write(f'c n=5 d=3 instance nc:128 Q={Q} T={T}\np cnf {n} {len(cl)}\n' + ''.join(' '.join(map(str, c)) + ' 0\n' for c in cl))
