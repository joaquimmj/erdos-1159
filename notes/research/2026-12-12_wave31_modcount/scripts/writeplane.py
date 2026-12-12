"""Write incidence file and a pruning-friendly singleton block order. Usage: writeplane.py q outprefix"""
import sys
from plane import plane

def good_order(n, lines):
    rem = [len(l) for l in lines]
    ptl = [[] for _ in range(n)]
    for li, l in enumerate(lines):
        for p in l: ptl[p].append(li)
    order = []; used = [False]*n
    for _ in range(n):
        best = None
        for p in range(n):
            if used[p]: continue
            key = (min(rem[l] for l in ptl[p]), sum(rem[l] for l in ptl[p]))
            if best is None or key < best[0]: best = (key, p)
        p = best[1]; used[p] = True; order.append(p)
        for l in ptl[p]: rem[l] -= 1
    return order

def write(q, pre, blocks=None):
    P, lines, idx, A, M = plane(q)
    n = len(P)
    with open(pre + ".inc", "w") as f:
        f.write(f"{n}\n")
        for l in lines: f.write(f"{len(l)} " + " ".join(map(str, l)) + "\n")
    if blocks is None:
        blocks = [[p] for p in good_order(n, lines)]
    with open(pre + ".blk", "w") as f:
        f.write(f"{len(blocks)}\n")
        for b in blocks: f.write(f"{len(b)} " + " ".join(map(str, b)) + "\n")

if __name__ == "__main__":
    write(int(sys.argv[1]), sys.argv[2])
