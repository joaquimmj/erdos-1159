"""The stored 21-point (1..4)-set of PG(2,11): each point is the centre of a central collineation
that stabilises the set.  Checks: (i) the max-hit map at each centre is an involution preserving S;
(ii) the 21 involutions generate a group of order 168; (iii) the number of unordered pairs
{P,Q} with s_P(Q) = s_Q(P) (equivalently (s_P s_Q)^3 = 1) is 84 = R_1 lower bound found by rk_recip.py."""
import sys, json
import numpy as np
from ff import GF, norm, read_set
from rk_stats import requests_at, count_forms, singular_mask

p = 11
F = GF(p)
S = read_set(sys.argv[1], F)
Sset = set(S)
allp = [(x, y, 1) for x in range(p) for y in range(p)] + [(x, 1, 0) for x in range(p)] + [(1, 0, 0)]
pid = {P: i for i, P in enumerate(allp)}

def perm_of(P, l):
    out = []
    for Q in allp:
        c = (l[0] * Q[0] + l[1] * Q[1] + l[2] * Q[2]) % p
        out.append(pid[norm(F, tuple((Q[i] + c * P[i]) % p for i in range(3)))])
    return tuple(out)

invs = {}
ok_inv = ok_stab = True
for P in S:
    cnt = count_forms(F, requests_at(F, S, Sset, P)).astype(np.int64)
    cnt[singular_mask(F, P)] = -1
    cnt[0] = -1
    b = int(cnt.argmax())
    l = (b // (p * p), (b // p) % p, b % p)
    g = perm_of(P, l)
    ok_inv &= all(g[g[i]] == i for i in range(len(allp)))
    ok_stab &= {allp[g[pid[Q]]] for Q in S} == Sset
    invs[P] = g
# group generated
gens = list(invs.values())
ident = tuple(range(len(allp)))
seen = {ident}
frontier = [ident]
while frontier and len(seen) <= 5000:
    nxt = []
    for h in frontier:
        for g in gens:
            k = tuple(g[h[i]] for i in range(len(allp)))
            if k not in seen:
                seen.add(k); nxt.append(k)
    frontier = nxt
rec = sum(1 for i, P in enumerate(S) for Q in S[i + 1:]
          if invs[P][pid[Q]] == invs[Q][pid[P]] and allp[invs[P][pid[Q]]] in Sset)
out = dict(n=len(S), all_involutions=bool(ok_inv), all_stabilise_S=bool(ok_stab), group_order=len(seen), reciprocal_pairs=rec)
print(json.dumps(out))
json.dump(out, open('out/klein_check.json', 'w'))
