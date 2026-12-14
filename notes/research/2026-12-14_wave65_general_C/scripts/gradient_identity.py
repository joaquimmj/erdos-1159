"""Check of memo Prop. 2.1 (tangent moment identity) and the corank of the tangent evaluation map.

For a blocking set S of PG(2,q), s = |S| <= 3q-2, j = 3q-2-s (and also j' = 2q-1-s if s <= 2q-1):
    sum over tangents l of  m(L_l) * c_l * P_l  =  0  in F_q^3   for every monomial m of degree j,
where L_l is a coordinate vector of l, P_l the lift of its contact point, c_l = prod_{x != P_l} <L_l, v_x>.
Then M[(m,i), l] = m(L_l) (P_l)_i has a kernel vector c with full support; corank = t1 - rank(M).
'generic' = max(1, t1 - (j+1)(j+3)) is the corank if only the fields h(L)*L are orthogonal to all contacts.

usage: python3 -B gradient_identity.py label p r spec_or_path
"""
import sys, os, json
import numpy as np
import tfield as T


def rank_mod(F, M):
    M = M.copy()
    rows, cols = M.shape
    rk = 0
    for c in range(cols):
        piv = np.nonzero(M[rk:, c])[0]
        if len(piv) == 0:
            continue
        i = rk + piv[0]
        if i != rk:
            M[[rk, i]] = M[[i, rk]]
        M[rk] = F.mul(M[rk], F.inv(M[rk, c]))
        nz = np.nonzero(M[:, c])[0]
        nz = nz[nz != rk]
        if len(nz):
            f = M[nz, c][:, None]
            M[nz] = F.add(M[nz], F.neg(F.mul(f, M[rk][None, :])))
        rk += 1
        if rk == rows:
            break
    return rk


def run(label, p, r, spec):
    F = T.GF(p, r)
    q = F.q
    S = T.read_set(spec, F) if os.path.exists(spec) else T.model_set(F, spec)
    s = len(S)
    AP = T.all_points(F)
    V = AP[S]
    ld = T.loads(F, V)
    out = dict(label=label, q=q, s=s, minload=int(ld.min()), cap=int(ld.max()))
    tan = np.where(ld == 1)[0]
    t1 = len(tan)
    out['t1'] = t1
    L = AP[tan]
    D = F.dot(L[:, None, :], V[None, :, :])        # (t1, s)
    ci = (D == 0).argmax(axis=1)
    P = V[ci]
    c = np.ones(t1, dtype=np.int64)
    for x in range(s):
        col = np.where(ci == x, 1, D[:, x])
        c = F.mul(c, col)
    degs = [3 * q - 2 - s] + ([2 * q - 1 - s] if s <= 2 * q - 1 else [])
    res = []
    for j in degs:
        if j < 0:
            continue
        # powers
        pw = [np.ones((t1, 3), dtype=np.int64)]
        for k in range(j):
            pw.append(F.mul(pw[-1], L))
        rowsM = []
        ok = True
        for a in range(j + 1):
            for b in range(j + 1 - a):
                m = F.mul(F.mul(pw[a][:, 0], pw[b][:, 1]), pw[j - a - b][:, 2])
                for i in range(3):
                    row = F.mul(m, P[:, i])
                    rowsM.append(row)
                    tot = F.mul(row, c)
                    acc = 0
                    if F.prime:
                        acc = int(tot.sum() % p)
                    else:
                        for v in tot.tolist():
                            acc = int(F.add(acc, v))
                    ok &= (acc == 0)
        M = np.array(rowsM, dtype=np.int64)
        rk = rank_mod(F, M) if (t1 and M.shape[0] * M.shape[1] <= 3_000_000) else None
        res.append(dict(j=j, identity=bool(ok), rows=int(M.shape[0]), rank=rk,
                        corank=(t1 - rk) if rk is not None else None,
                        generic=max(1, t1 - (j + 1) * (j + 3)) if j <= q - 1 else None))
    out['degrees'] = res
    return out


if __name__ == '__main__':
    o = run(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
    os.makedirs('out', exist_ok=True)
    with open('out/gradient_identity.jsonl', 'a') as f:
        f.write(json.dumps(o) + '\n')
    print(json.dumps(o))
