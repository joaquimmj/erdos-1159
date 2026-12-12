# Positive control for the curve sampler: the kr:3 witness at p = 151 is a union of K_3-orbits, i.e.
# of cubic curves y z^2 = c x^3 (in the file's frame).  Count points by the invariant c = y z^2 / x^3.
import sys, collections
p = int(sys.argv[1]); path = sys.argv[2]
pts = [tuple(int(t) % p for t in l.split()[:3]) for l in open(path) if l.strip() and not l.startswith('#')]
inv = lambda a: pow(a, p - 2, p)
cnt = collections.Counter()
other = 0
for x, y, z in pts:
    if x and y and z:
        cnt[y * z * z * inv(pow(x, 3, p)) % p] += 1
    else:
        other += 1
print(f"p={p} s={len(pts)} points off the coordinate triangle by c = y z^2/x^3: "
      f"{sorted(cnt.values(), reverse=True)[:8]} (classes={len(cnt)}), on triangle: {other}")
