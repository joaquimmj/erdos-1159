# numeric check of exact identities (P1 variance, P2 Wiener lower bound, P3 pencil inversion)
import numpy as np, singer
rng=np.random.default_rng(1)
for p in [7,13,31]:
    P=singer.Plane(p); N=P.N; q=p
    for s in [q, 3*q, N//3]:
        S=rng.choice(N,s,replace=False)
        x=np.zeros(N); x[S]=1
        L=P.loads(x); mu=s*(q+1)/N
        var=((L-mu)**2).sum()
        # P1: sum (L-mu)^2 = q s (N-s)/N
        Shat=np.fft.fft(x)
        wien=np.abs(Shat[1:]).sum()
        # P3: pencil sums of L = s + q 1_S
        pen=P.pencil(L)
        print(p,s, round(var,6), q*s*(N-s)/N, "Wiener*sqrt(q)/N=",round(np.sqrt(q)*wien/N,3)," >= sqrt(q)(1-s/N)=",round(np.sqrt(q)*(1-s/N),3),
              " maxdev=",round(np.abs(L-mu).max(),3), " pencil ok:", np.allclose(pen, s+q*x))
