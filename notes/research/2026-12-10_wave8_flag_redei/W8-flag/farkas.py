"""Exact Farkas certificate for LP-infeasibility of the flag system (x>=0, no upper bounds):
find y with A^T y >= 0 and b.y = -1 ; verify exactly in Fractions."""
import sys, json
import numpy as np
from fractions import Fraction
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from flag import Flag, tvec

def certificate(F, scale_try=(1,2,3,4,6,12,24,36,48,60,120,720,5040)):
    n, m = len(F.vars), len(F.eqs)
    r, c, v = [], [], []
    b = np.zeros(m)
    for k, (row, rhs, tag) in enumerate(F.eqs):
        for var, co in row.items():
            r.append(F.vidx[var]); c.append(k); v.append(co)
        b[k] = rhs
    AT = coo_matrix((v, (r, c)), shape=(n, m)).tocsr()
    # minimize sum |y| approx: y free; constraints -A^T y <= 0, b.y = -1
    res = linprog(np.zeros(m), A_ub=-AT, b_ub=np.zeros(n), A_eq=b.reshape(1, -1), b_eq=[-1],
                  bounds=[(-1e4, 1e4)] * m, method='highs')
    if res.status != 0:
        return None, 'no ray found: ' + res.message
    y = res.x
    for den in scale_try + tuple(range(2, 2000)):
        Y = [Fraction(round(yy * den), den) for yy in y]
        ok, msg = verify(F, Y)
        if ok:
            return Y, msg
    return None, 'rationalisation failed'

def verify(F, Y):
    col = {}
    rhs = Fraction(0)
    for k, (row, b, tag) in enumerate(F.eqs):
        if Y[k] == 0: continue
        rhs += Y[k] * b
        for var, co in row.items():
            col[var] = col.get(var, 0) + Y[k] * co
    if any(val < 0 for val in col.values()):
        return False, 'neg column'
    if rhs >= 0:
        return False, 'rhs nonneg'
    return True, f'b.y={rhs}, support={sum(1 for yy in Y if yy)} rows'

if __name__ == '__main__':
    q, s = int(sys.argv[1]), int(sys.argv[2])
    minimal = len(sys.argv) > 3 and sys.argv[3] == 'min'
    for t3 in range(0, 3 * q * q):
        t = tvec(q, s, t3)
        if t is None: continue
        F = Flag(q, s, t, minimal=minimal)
        F.ub = [None] * len(F.ub)
        Y, msg = certificate(F)
        print(q, s, t3, t, 'CERT' if Y else 'NOCERT', msg)
        if Y:
            tags = [(str(F.eqs[k][2]), str(Y[k])) for k in range(len(Y)) if Y[k]]
            json.dump(tags, open(f'farkas_q{q}_s{s}_t{t3}.json', 'w'))
