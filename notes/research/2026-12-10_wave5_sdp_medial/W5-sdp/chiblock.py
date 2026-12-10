import sympy as sp
q, s = sp.symbols('q s', positive=True)
N = q**2+q+1
C2 = lambda n: n*(n-1)/2
K = s*(s-1)/N
al = s/N
be = K/(N-1)
gc = K/(3*sp.binomial(q+1,3)).expand(func=True)
gc = 2*K/((q+1)*q*(q-1))
gt = K*(s-4)/((N-1)*q**2)
dc = 2*K/((q+1)*q*(q-1)*(q-2))
d31 = 2*K*(s-4)/((q+1)*q*(q-1)*q**2)
dQ = K*(s-4)*(s-9)/((N-1)*q**2*(q-1)**2)
Hp = (q-1)*gc + q**2*gt; H = be + Hp
Phi = C2(q-1)*dc + 2*q**2*(q-1)*d31 + q**2*(q-1)**2/2*dQ
Gin = q*(be + 2*(q-1)*gc + C2(q-1)*dc) + q**2*(q*gt + C2(q)*d31)
Gout = (q+1)*(q*gt + C2(q)*d31) + (q**2-1)*(q*d31 + C2(q)*dQ)
Wsame = C2(q+1)*be + C2(q+1)*2*(q-1)*gc + C2(q+1)*C2(q-1)*dc
Wdiff = q**2*gt + 2*q*C2(q)*d31 + C2(q)**2*dQ
k11 = al-be; k12 = (N-1)*be - H; k13 = q*(q*be + C2(q)*gc - C2(q+1)*gt)
k22 = (N-1)*H - be - 3*Hp - 2*Phi; k23 = q*(Gin-Gout); k33 = q*(Wsame-Wdiff)
Km = sp.Matrix([[k11,k12,k13],[k12,k22,k23],[k13,k23,k33]])
import pickle
pickle.dump(Km, open('Kchi.pkl','wb'))
import math
for qq in [7, 11, 13]:
    for sg in (-1,1):
        ss = ((4*qq+5)+sg*math.sqrt(24*qq+9))/2
        Kn = sp.matrix2numpy(Km.subs({q:qq, s:ss}), dtype=float)
        import numpy as np
        # generalized: eigen of M on span{u1,u2,u3} -> need Gram of u's: G11=||F||^2, G22=<u2,u2>, ...
        print(qq, round(ss,3), np.linalg.eigvalsh(Kn))
