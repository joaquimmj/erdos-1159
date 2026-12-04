"""Typed CNF for case 11-34, t4 = 82 of PG(2,13) (triangle frame). See NOTE.md section 11-34/82.
Type lists = union of the two integer level-1 solutions (check_1134.py proves the list exactly).
Frame: the three 2-secants L1, L2, L3 form a triangle (NOTE.md, Lemma T); vertices R23=(1,0,0), R13=(0,1,0),
R12=(0,0,1), L1={x=0}, L2={y=0}, L3={z=0}; by the diagonal torus W1=(0,1,1) in S on L1, W3=(1,0,1) in S on L2.
usage: python3 g11_34_82.py out.cnf [cube]   cube = 'a,b' fixes W2=(0,1,a) on L1 and W4=(b,0,1) on L2; 'a,b,c,d' also W5=(1,c,0), W6=(1,d,0) (optional)."""
import sys
from typed import build, dimacs
from gen_cube import norm
p = 13
T, U, W, Z = (3,0,0,11), (2,0,3,9), (2,1,1,10), (1,0,6,7)
O6, O4, O2, V, R = (7,0,1,6), (6,0,4,4), (5,0,7,2), (6,1,2,5), (6,2,0,6)
def make(cube=None):
    from gen_cube import plane
    pts, idx, lines = plane(p)
    lid = lambda u: idx[norm(u, p)]
    L = [lid((1,0,0)), lid((0,1,0)), lid((0,0,1))]
    on = lambda i, li: i in lines[li]
    ov = {}
    for i, P in enumerate(pts):
        k = sum(on(i, li) for li in L)
        if k == 2: ov[i] = ([], [R])
        elif k == 1: ov[i] = ([W], [V])
        else: ov[i] = ([T, U, Z], [O6, O4, O2])
    units = [idx[(0,1,1)] + 1, idx[norm((1,0,1), p)] + 1]
    if cube:
        a, b = cube[:2]
        units += [idx[norm((0,1,a), p)] + 1, idx[norm((b,0,1), p)] + 1]
        if len(cube) == 4:   # W5=(1,c,0), W6=(1,d,0)
            units += [idx[norm((1,cube[2],0), p)] + 1, idx[norm((1,cube[3],0), p)] + 1]
    # type counts of the two integer level-1 solutions (exact, from the verified certificate):
    #   sol1: T 8, U 20, W 6, O6 95, O4 20, O2 1, V 30, R 3;  sol2: T 9, U 18, Z 1, W 6, O6 94, O4 22, V 30, R 3
    tc = {(1, T): (8, 9), (1, U): (18, 20), ((1, Z), (0, O2)): (1, 1), (0, O4): (20, 22), (0, O6): (94, 95)}
    cnf, *_ = build(p, [], [], units, s=34, t=(76,3,22,82), override=ov, fixsize={li: (2 if li in L else -2) for li in range(len(lines))}, typecount=tc)
    return cnf
if __name__ == '__main__':
    cube = tuple(map(int, sys.argv[2].split(','))) if len(sys.argv) > 2 else None
    cnf = make(cube)
    with open(sys.argv[1], 'w') as f: dimacs(cnf, f, ['case 11-34 t4=82 triangle frame cube=%s' % (cube,)])
