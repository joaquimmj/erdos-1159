"""Points of PG(2,q) in affine/ideal form. Affine point (x, y) = (x:y:1). Ideal point m in 0..q-1 is the slope
direction (1:m:0); ideal point q is the vertical direction (0:1:0). A set S is a pair (aff, ideal):
aff is a list of (x, y), ideal is a list of direction indices."""
import numpy as np


def from_proj(F, pts):
    aff, ide = [], []
    for (x, y, z) in pts:
        x, y, z = x % F.q if F.h == 1 else x, y % F.q if F.h == 1 else y, z % F.q if F.h == 1 else z
        if z:
            iz = int(F.inv[z])
            aff.append((int(F.mul[x, iz]), int(F.mul[y, iz])))
        elif x:
            ide.append(int(F.mul[y, F.inv[x]]))
        else:
            assert y
            ide.append(F.q)
    assert len(set(aff)) == len(aff) and len(set(ide)) == len(ide)
    return sorted(aff), sorted(ide)


def from_index(F, idx):
    """index convention of the wave-25 plane builder (Desarguesian plane): affine x*q+y, ideal q*q+i."""
    q = F.q
    aff = [(i // q, i % q) for i in idx if i < q * q]
    ide = [i - q * q for i in idx if i >= q * q]
    assert all(0 <= i <= q for i in ide)
    return sorted(aff), sorted(ide)


def loads(F, S):
    """line loads: array (q+1, q) for affine lines by (direction, intercept) and the load of the line at infinity."""
    q = F.q
    aff, ide = S
    L = np.zeros((q + 1, q), dtype=np.int64)
    for (x, y) in aff:
        for m in range(q):
            b = F.sub(y, int(F.mul[m, x]))
            L[m, b] += 1
        L[q, x] += 1
    for i in ide:
        L[i, :] += 1
    return L, len(ide)


def cap(F, S):
    L, linf = loads(F, S)
    return int(min(L.min(), linf)), int(max(L.max(), linf))
