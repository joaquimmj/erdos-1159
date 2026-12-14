"""Prime-field control for the pencil-independence step: two cuspidal cubics
y = x^3, y = nu x^3 over F_p; exact fractions over all p^2 non-vertical lines of
(split both) and (empty both); predictions 1/36 and 1/9 (independent S3 x S3)."""
import numpy as np, json
def rootcount(p):
    rc = np.zeros((p, p), dtype=np.int64)
    X = np.arange(p)
    for m in range(p):
        np.add.at(rc[m], (X**3 - m * X) % p, 1)
    return rc
res = []
for p in [101, 103, 211, 307, 401, 503]:
    rc = rootcount(p)
    M = np.arange(p)
    nus = [n for n in range(2, p) if pow(n, (p - 1) // 2, p) == p - 1][:4] + [n for n in range(2, p) if pow(n, (p - 1) // 2, p) == 1][:2]
    for nu in nus:
        inv = pow(nu, p - 2, p)
        rc2 = rc[(M[:, None] * inv) % p, (M[None, :] * inv) % p]
        s33 = float(((rc == 3) & (rc2 == 3)).mean()); s00 = float(((rc == 0) & (rc2 == 0)).mean())
        res.append(dict(p=p, nu=nu, nu_square=pow(nu, (p - 1) // 2, p) == 1,
                        split_both=round(s33, 5), empty_both=round(s00, 5)))
        print(res[-1])
print('predictions: split_both 1/36 =', round(1 / 36, 5), ' empty_both 1/9 =', round(1 / 9, 5))
json.dump(res, open('out/prime_control.json', 'w'), indent=1)
