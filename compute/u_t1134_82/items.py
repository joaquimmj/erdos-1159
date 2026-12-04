"""Item list of the experiment (exhaustive split of case 11-34, t4 = 82, triangle frame; NOTE.md section 3.4).
Items 'a,b,c,d' with abcd a cube in GF(13)* (the others are impossible by the triangle lemma of section 3.5): W2 = (0,1,a) on L1, W4 = (b,0,1) on L2, S cap L3 = {(1,c,0), (1,d,0)}, c < d.
(a, b) runs over representatives of the 21 orbits of {2..12}^2 under a -> 1/a, b -> 1/b, (a,b) -> (b,a)."""
import sys
p = 13
inv = lambda a: pow(a, -1, p)
cls = lambda a: min(a, inv(a))
reps = sorted({cls(a) for a in range(2, p)})            # [2, 3, 4, 5, 6, 12]
AB = [(a, b) for i, a in enumerate(reps) for b in reps[i:]]
CD = [(c, d) for c in range(1, p) for d in range(c + 1, p)]
CUBES = {pow(g, 3, p) for g in range(1, p)}               # {1, 5, 8, 12}
# Segre/Menelaus condition (NOTE.md section 3.5, test_segre.py): a*b*c*d must be a cube in GF(13)*.
ALL = ['%d,%d,%d,%d' % (a, b, c, d) for (a, b) in AB for (c, d) in CD]
ITEMS = [it for it in ALL if eval(it.replace(',', '*')) % p in CUBES]
def check():
    """orbit reps cover every (a, b) in {2..12}^2"""
    for a in range(2, p):
        for b in range(2, p):
            x, y = sorted((cls(a), cls(b)))
            assert (x, y) in AB, (a, b)
    assert len(AB) == 21 and len(CD) == 66 and len(ALL) == 1386
if __name__ == '__main__':
    check()
    chunk, chunks = int(sys.argv[1]), int(sys.argv[2])
    # interleave so every chunk gets every (a,b) class
    for i, it in enumerate(ITEMS):
        if i % chunks == chunk: print(it)
