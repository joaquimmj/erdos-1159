"""q = 27 contrast: the graph U of the F_3-linear map x -> x^3 has loads <= 3 and
determines only 13 of 28 directions (Lovász–Schrijver fails at q = 27).  Try to
complete U to a (1..C)-set by local search with U forced, then compute nu at the
flag (P = vertical point, l = line at infinity)."""
import sys
from plane import Plane
from capsearch import search
from nu import nu
q, C, seed = 27, int(sys.argv[1]), int(sys.argv[2])
P = Plane(q)
F = P.F
U = [P.idx[(x, F.pw(x, 3), 1)] for x in range(q)]
dirs = set()
for a in range(q):
    for b in range(a + 1, q):
        dirs.add(F.mul[F.sub(F.pw(b, 3), F.pw(a, 3))][F.inv[F.sub(b, a)]])
print('U determines', len(dirs), 'finite directions + vertical undetermined; max load',
      max(P.loads(U)))
S = search(P, C, seed, fixed=U, iters=300000)
if S is None:
    print('no completion found (C=%d)' % C)
else:
    Pt = P.idx[(0, 1, 0)]
    linf = [j for j in P.pt_lines[Pt] if all(P.pts[i][2] == 0 for i in P.lines[j])][0]
    assert Pt not in S
    print('completion |S| =', len(S), 'loads', min(P.loads(S)), max(P.loads(S)))
    print('nu at (vertical point, line at infinity):', nu(P, S, Pt, linf, 0, 30),
          'needed (q-1)/2 =', (q - 1) // 2)
    open('../data/q27_subfield_completion_C%d.txt' % C, 'w').write(' '.join(map(str, S)))
