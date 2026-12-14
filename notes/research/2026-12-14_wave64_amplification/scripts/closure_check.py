"""Check of Proposition 3 (memo section 3): for lam not in {0,1}, the smallest subset M of GF(q)
containing 0, 1 and closed under a o b = (1-lam) a + lam b is the subfield F_p(lam).
Also: homotheties of ratio lam about P and mu about Q agree on (Q, P) iff lam + mu = 1.
Exhaustive over lam for q in {5, 7, 11, 13, 8, 9, 16, 27, 32}."""
import json
from ff import GF

def closure(F, lam):
    one_minus = int(F.sub[1, lam])
    M = {0, 1}
    while True:
        nxt = {int(F.add[F.mul[one_minus, a], F.mul[lam, b]]) for a in M for b in M} | M
        if nxt == M:
            return M
        M = nxt

def subfield(F, lam):
    K = {0, 1}
    while True:
        nxt = K | {int(F.add[a, b]) for a in K for b in K} | {int(F.mul[a, b]) for a in K for b in K} | {lam}
        if nxt == K:
            return K
        K = nxt

res = {}
for (p, r) in [(5, 1), (7, 1), (11, 1), (13, 1), (2, 3), (3, 2), (2, 4), (3, 3), (2, 5)]:
    F = GF(p, r)
    q = F.q
    ok = True
    sizes = {}
    for lam in range(2, q):
        M, K = closure(F, lam), subfield(F, lam)
        ok &= (M == K)
        sizes[len(M)] = sizes.get(len(M), 0) + 1
    # reciprocity identity on the affine line: P + lam (Q - P) == Q + mu (P - Q) iff lam + mu = 1
    ok2 = True
    for lam in range(q):
        for mu in range(q):
            Pp, Qq = 0, 1
            lhs = int(F.add[Pp, F.mul[lam, F.sub[Qq, Pp]]])
            rhs = int(F.add[Qq, F.mul[mu, F.sub[Pp, Qq]]])
            ok2 &= ((lhs == rhs) == (int(F.add[lam, mu]) == 1))
    res[q] = dict(closure_equals_subfield=bool(ok), closure_sizes=sizes, reciprocity_identity=bool(ok2))
    print(q, res[q])
json.dump(res, open('out/closure_check.json', 'w'), indent=1)
