"""For each p in a torus-scan json: best cap, the r-classes achieving it, and the 'height' of r:
min max(|u|,|w|) over w != 0 with r*w = u mod (p-1) (the orbit y = c x^r lies on the curve y^w = c^w x^u;
height <= D iff the orbit lies on an affine curve of degree <= ~2D)."""
import sys, json

def height(r, n):
    best = None
    for w in range(1, n):
        u = r*w % n
        u = min(u, n-u)
        h = max(w, u)
        if best is None or h < best: best = h
        if w > (best or n): break
    return best

if __name__ == '__main__':
    for fn in sys.argv[1:]:
        data = json.load(open(fn))
        for p, rows in sorted(data.items(), key=lambda t: int(t[0])):
            p = int(p); n = p-1
            caps = [rr for rr in rows if len(rr) > 2 and isinstance(rr[2], int)]
            if not caps: print(p, 'none'); continue
            bc = min(rr[2] for rr in caps)
            win = [(rr[0], height(rr[0], n), len(rr[3])) for rr in caps if rr[2] == bc]
            allh = sorted(height(rr[0], n) for rr in rows)
            print(p, 'best cap', bc, 'winners (r,height,b)', win, 'heights of all classes', allh[:12])
