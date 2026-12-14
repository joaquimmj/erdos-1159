"""Summarise out/stress_main.txt by prime range."""
import sys, numpy as np
rows = [l.split() for l in open(sys.argv[1]) if not l.startswith('#')]
A = np.array([[float(x) for x in r] for r in rows])
cols = ('p m d lam maxL kstar R3 R4 R5 R6 z3 z4 z5 z6 n3 full J3rel J3norm J3rms n4 J4rel J4norm secs').split()
c = {k: i for i, k in enumerate(cols)}
print('pairs', len(A), 'primes', len(set(A[:, 0])), 'p range', int(A[:, 0].min()), int(A[:, 0].max()),
      'lam range %.3f..%.3f' % (A[:, 3].min(), A[:, 3].max()), 'full-J3 pairs', int(A[:, c['full']].sum()))
print('range | pairs | J3 max|dev|/main (max) | J3 norm (mean, max) | J3 rms/sqrt(main) (min,max) | J4 max|dev|/main (max) | max|z3|,max|z4| | min maxL | min(maxL-k*) | max(maxL-k*)')
for lo, hi in ((1e3, 1e4), (1e4, 3e4), (3e4, 1.01e5)):
    B = A[(A[:, 0] >= lo) & (A[:, 0] < hi)]
    if len(B) == 0: continue
    print('%6d-%6d | %3d | %.4f | %.2f, %.2f | %.4f, %.4f | %.4f | %.2f, %.2f | %d | %d | %d' % (
        lo, hi, len(B), B[:, c['J3rel']].max(), B[:, c['J3norm']].mean(), B[:, c['J3norm']].max(),
        B[:, c['J3rms']].min(), B[:, c['J3rms']].max(), B[:, c['J4rel']].max(),
        np.abs(B[:, c['z3']]).max(), np.abs(B[:, c['z4']]).max(), B[:, c['maxL']].min(),
        (B[:, c['maxL']] - B[:, c['kstar']]).min(), (B[:, c['maxL']] - B[:, c['kstar']]).max()))
# lambda bands
print('lambda band | pairs | J3rel max | J3norm max | min maxL | median maxL')
for lo, hi in ((0.5, 1), (1, 2), (2, 4), (4, 6.01)):
    B = A[(A[:, 3] >= lo) & (A[:, 3] < hi)]
    if len(B) == 0: continue
    print('%.1f-%.1f | %d | %.4f | %.2f | %d | %.1f' % (lo, hi, len(B), B[:, c['J3rel']].max(), B[:, c['J3norm']].max(),
          B[:, c['maxL']].min(), np.median(B[:, c['maxL']])))
# decay of J3rel with p at fixed-ish lambda: regress log J3rel on log p and log lam
X = np.c_[np.ones(len(A)), np.log(A[:, 0]), np.log(A[:, 3])]
y = np.log(A[:, c['J3rel']])
coef = np.linalg.lstsq(X, y, rcond=None)[0]
print('fit log(J3 max|dev|/main) = %.2f %+.3f log p %+.3f log lam' % tuple(coef))
y = np.log(A[:, c['J4rel']])
coef = np.linalg.lstsq(X, y, rcond=None)[0]
print('fit log(J4 max|dev|/main) = %.2f %+.3f log p %+.3f log lam' % tuple(coef))
i = np.argmax(A[:, c['J3norm']]); print('worst J3norm pair p=%d m=%d lam=%.3f norm=%.3f rel=%.4f' % (A[i,0], A[i,1], A[i,3], A[i,c['J3norm']], A[i,c['J3rel']]))
i = np.argmax(np.abs(A[:, c['z4']])); print('worst |z4| pair p=%d m=%d lam=%.3f z3=%.2f z4=%.2f z5=%.2f maxL=%d k*=%d' % (A[i,0], A[i,1], A[i,3], A[i,c['z3']], A[i,c['z4']], A[i,c['z5']], A[i,c['maxL']], A[i,c['kstar']]))
