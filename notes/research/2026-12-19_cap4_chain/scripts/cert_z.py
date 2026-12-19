"""Exact rational dual certificate of z >= z0 at the window centre, d = 3 (memo 2026-12-19_cap4_chain, §5).
Dual : f(R,B)=y0+y1 R+y2 B+q11 R(R-1)+q22 B(B-1)+q12 RB <= 1[(R,B)=(1,1)] pour tout type admissible,
-Q copositive (Q=[[q11,q12/2],[q12/2,q22]]).  Alors z >= g(a,b)=y0+y1 a+y2 b+q11 a^2+q22 b^2+q12 ab.
Preuve : z = E_mu[1_(1,1)] >= E_mu f = g - <Q,Delta> >= g  (Delta dans le cone CP)."""
import sys, numpy as np, cvxpy as cp
from fractions import Fraction as F
RMAX = 40
TY = [(R, B) for R in range(RMAX+1) for B in range(RMAX+1) if (R-B) % 3 == 0 and R+B >= 2]
def dual(a, b, eps=2e-4):
    y = cp.Variable(3); q = cp.Variable(3)  # q11,q22,q12
    Nn = cp.Variable(nonneg=True)
    # -Q + [[0,N],[N,0]] PSD  <=> -Q copositive en 2x2 ; on impose marge eps I
    M = cp.bmat([[-q[0]-eps, -q[2]/2-Nn], [-q[2]/2-Nn, -q[1]-eps]])
    cons = [M >> 0]
    for (R, B) in TY:
        cons.append(y[0]+y[1]*R+y[2]*B+q[0]*R*(R-1)+q[1]*B*(B-1)+q[2]*R*B <= (1 if (R, B) == (1, 1) else 0))
    obj = y[0]+y[1]*a+y[2]*b+q[0]*a*a+q[1]*b*b+q[2]*a*b
    pr = cp.Problem(cp.Maximize(obj), cons); pr.solve(solver='CLARABEL')
    return pr.value, np.concatenate([y.value, q.value])
def rat(x, den=10**6): return F(round(x*den), den)
def verify(c, blo, bhi, d=F(3)):
    y0, y1, y2, q11, q22, q12 = c
    # (ii) copositivite stricte de -Q : q11<0, q22<0, q12 < 2 sqrt(q11 q22)
    assert q11 < 0 and q22 < 0 and (q12 <= 0 or q12*q12 < 4*q11*q22), 'copositivite'
    # lambda : min de -Q sur le simplexe R+B=1 (minorant rationnel par grille + marge)
    f = lambda R, B: y0+y1*R+y2*B+q11*R*(R-1)+q22*B*(B-1)+q12*R*B
    # -Q(x,1-x) concave? quadratique en x ; min sur [0,1] aux bords ou sommet
    A2 = -(q11+q22-q12); A1 = -(-2*q22+q12); A0 = -q22   # -Q(x,1-x)=A2 x^2+A1 x+A0
    cand = [F(0), F(1)] + ([-A1/(2*A2)] if A2 != 0 and 0 < -A1/(2*A2) < 1 else [])
    lam = min(A2*x*x+A1*x+A0 for x in cand); assert lam > 0
    Lmax = max(abs(y1-q11), abs(y2-q22))
    n0 = int((Lmax + ((Lmax*Lmax+4*lam*abs(y0)) ** 0.5 if True else 0)) / (2*lam)) + 2
    n0 = int(float(Lmax)/float(lam) + (float(abs(y0))/float(lam))**0.5) + 3
    # entiers : tous les coefficients ont denominateur 10^6
    Dn = 10**6; Y = [int(v*Dn) for v in (y0, y1, y2, q11, q22, q12)]
    assert all(F(Yi, Dn) == v for Yi, v in zip(Y, (y0, y1, y2, q11, q22, q12)))
    vi = 0
    for n in range(2, n0+1):
        for R in range(0, n+1):
            B = n-R
            if (R-B) % 3: continue
            val = Y[0]+Y[1]*R+Y[2]*B+Y[3]*R*(R-1)+Y[4]*B*(B-1)+Y[5]*R*B - (Dn if (R, B) == (1, 1) else 0)
            if val > vi: vi = val
    y0 = y0 - F(vi, Dn)   # correction d'arrondi : rend le certificat exactement admissible
    f = lambda R, B: y0+y1*R+y2*B+q11*R*(R-1)+q22*B*(B-1)+q12*R*B
    # au-dela de n0 : f <= -lam n^2 + Lmax n + |y0| < 0  (verifie numeriquement la marge)
    assert -lam*n0*n0 + Lmax*n0 + abs(y0) < 0
    # (iii) min de g sur b in [blo,bhi], a = d-b : g quadratique en b
    g = lambda b: y0+y1*(d-b)+y2*b+q11*(d-b)**2+q22*b*b+q12*(d-b)*b
    c2 = q11+q22-q12
    pts = [blo, bhi]
    if c2 > 0:
        c1 = (g(F(1))-g(F(0))) - c2   # g(b)=c2 b^2 + c1 b + c0
        bv = -c1/(2*c2)
        if blo < bv < bhi: pts.append(bv)
    return min(g(x) for x in pts), n0
if __name__ == '__main__':
    d = F(3); z0 = F(27, 100)
    grid = [F(75, 100)+F(k, 400) for k in range(0, 301)]  # pas 1/400 jusqu'a 1.5
    out = []
    i = 0
    worst = None
    while i < len(grid)-1:
        blo = grid[i]; j = min(i+8, len(grid)-1)
        while True:
            bhi = grid[j]; bm = (blo+bhi)/2
            v, c = dual(float(d-bm), float(bm))
            cr = [rat(x) for x in c]
            try:
                gmin, n0 = verify(cr, blo, bhi, d)
            except AssertionError as e:
                gmin = None
            if gmin is not None and gmin >= z0:
                break
            j = i+(j-i)//2
            if j == i: raise SystemExit(f'echec en b={float(blo)}')
        worst = gmin if worst is None or gmin < worst else worst
        out.append((float(blo), float(bhi), float(gmin), n0))
        i = j
    for o in out: print('b in [%.4f,%.4f] : g_min = %.5f (types verifies jusqu a N=%d)' % o)
    print('CERTIFIE : z >= %.5f >= 0.27 pour d=3, b in [3/4,3/2]' % float(worst))
