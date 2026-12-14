"""Direct tests of Lemma 2 (multiplicity transfer) and Lemma 3 (squared multiplicities in the directional resultant).

Lemma 2.  R(X,Y;u,v) a form of degree r in (u,v) with deg_(X,Y) R <= j, R* = R(X,Y;U,V).  For j < p and a < p:
          Y^a | R*   <=>   R in (Y, v)^a.
   Test: the two F_p-vector spaces {R : Y^a | R*} and {R in (Y,v)^a} (forms of degree r, base degree <= j) have the same
   dimension for j < p, and the first is strictly larger for some j >= p (so the tool has no content when k >= p).
Lemma 3.  R in (Y,v)^a non-invariant  =>  Y^(a^2) divides Res_v(R(X,Y;1,v), (DR)(X,Y;1,v)),  D = u d/dX + v d/dY.
   Test on random forms.
Usage: python3 -B lemma23.py > ../out/lemma23.txt"""
import random, itertools
import flint
from qform import to_xy, rank_null

def rank(M, p):
    M = [r[:] for r in M]; rk = 0
    ncol = len(M[0])
    for c in range(ncol):
        k_ = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if k_ is None: continue
        M[rk], M[k_] = M[k_], M[rk]
        inv = pow(M[rk][c], p - 2, p)
        M[rk] = [a * inv % p for a in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk

def spaces(p, r, j, a):
    mons = [(i, l, r - b, b) for i in range(j + 1) for l in range(j + 1 - i) for b in range(r + 1)]
    # linear map R -> coefficients of R* at Y-exponent < a
    cols = []
    for m in mons:
        Rs = to_xy({m: 1}, p)
        cols.append({k_: c for k_, c in Rs.items() if k_[1] < a})
    keys = sorted(set(k_ for c in cols for k_ in c))
    M = [[c.get(k_, 0) for c in cols] for k_ in keys]
    dimA = len(mons) - (rank(M, p) if M else 0)
    dimB = sum(1 for (i, l, _, b) in mons if l + b >= a)
    return len(mons), dimA, dimB

if __name__ == '__main__':
    rng = random.Random(3)
    ok = True
    print("Lemma 2: p, r, j, a, dim{forms}, dim{Y^a | R*}, dim (Y,v)^a")
    for p in (3, 5, 7):
        for r in (1, 2, 3):
            for a in (1, 2, 3):
                if a >= p: continue
                for j in sorted(set([1, 2, p - 2, p - 1, p, p + 1])):
                    if j < 1: continue
                    n, dA, dB = spaces(p, r, j, a)
                    flag = 'equal' if dA == dB else 'LARGER'
                    if j < p and dA != dB: ok = False
                    print(f"  p={p} r={r} j={j} a={a}: {n} {dA} {dB}  {flag}{'  (j >= p)' if j >= p else ''}")
    print("Lemma 3: random R in (Y,v)^a, order of Y in the resultant (must be >= a^2)")
    for p in (5, 7, 11):
        ctx = flint.nmod_mpoly_ctx.get(('x', 'y', 'u', 'v'), p)
        X, Y, U, V = ctx.gens()
        one = ctx.from_dict({(0, 0, 0, 0): 1})
        for r, j, a in ((1, 3, 1), (2, 3, 2), (2, 4, 2), (3, 4, 2), (3, 4, 3), (4, 4, 3)):
            if j >= p or a > r + 0 and a > j: continue
            for rep in range(4):
                d = {}
                for i in range(j + 1):
                    for l in range(j + 1 - i):
                        for b in range(r + 1):
                            if l + b >= a and rng.random() < 0.8:
                                d[(i, l, r - b, b)] = rng.randrange(1, p)
                R = ctx.from_dict(d)
                DR = U * R.derivative(0) + V * R.derivative(1)
                Ru = R.compose(X, Y, one, V); Du = DR.compose(X, Y, one, V)
                if Ru.degrees()[3] == 0 or Du.degrees()[3] == 0: continue
                res = Ru.resultant(Du, 3)
                if res == 0:
                    print(f"  p={p} r={r} j={j} a={a}: resultant 0 (common factor), skipped"); continue
                ordY = min(int(k_[1]) for k_ in res.to_dict())
                good = ordY >= a * a
                ok &= good
                print(f"  p={p} r={r} j={j} a={a}: ord_Y = {ordY} >= {a*a}: {good}; deg res = {res.total_degree()} <= {(2*r+1)*j - r}")
                ok &= res.total_degree() <= (2 * r + 1) * j - r
    print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
