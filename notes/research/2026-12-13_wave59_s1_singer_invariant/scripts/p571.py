"""The p = 571 cap-8 record (3 cosets of the index-453 Singer subgroup, d = 721) against Theorems A and B,
and the lower bounds of Theorem A for every index m | N at p = 571."""
import math
from collections import Counter
from singer import singer_D, divisors, L_of, loads
from minC import bd_lb
q = 571
N, D = singer_D(q)
for m in divisors(N):
    if m in (1, N): continue
    L = L_of(N, D, m)
    print("m", m, "d", N // m, "d/q %.2f" % ((N // m) / q), "maxL", max(L), "BD", bd_lb(q, m),
          "(q+d)/(q+1) %.2f" % ((q + N // m) / (q + 1)), "Thm B degree >= %.1f" % math.sqrt((N // m) / 3))
L = L_of(N, D, 453)
print("L histogram m=453:", sorted(Counter(L).items()))
# the published record is T = {0, 86, 271} in the model of compute/lsinv; in this model search for a 3-set with cap 8
best = None
for a in range(1, 453):
    for b in range(a + 1, 453):
        ld = loads(L, [0, a, b])
        if min(ld) >= 1 and max(ld) <= 8:
            best = (a, b, max(ld)); break
    if best: break
print("a cap-8 3-coset union in this model:", best)
