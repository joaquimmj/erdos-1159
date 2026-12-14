import random
from fractions import Fraction
def norm(g,p):
    # det of multiplication by alpha=sum g_t z^t on Z[z]/(Phi_p), basis 1..z^{p-2}
    n=p-1
    def red(c):  # c list len p (coeffs of z^0..z^{p-1}) -> reduce z^{p-1} = -sum
        c=c[:]; t=c[p-1]; return [c[i]-t for i in range(n)]
    M=[]
    for k in range(n):
        c=[0]*p
        for t in range(p): c[(t+k)%p]+=g[t]
        M.append(red(c))
    # exact det via Bareiss
    A=[row[:] for row in M]; sign=1; prev=1
    for k in range(n-1):
        if A[k][k]==0:
            sw=next((i for i in range(k+1,n) if A[i][k]!=0),None)
            if sw is None: return 0
            A[k],A[sw]=A[sw],A[k]; sign=-sign
        for i in range(k+1,n):
            for j in range(k+1,n):
                A[i][j]=(A[i][j]*A[k][k]-A[i][k]*A[k][j])//prev
        prev=A[k][k]
    return sign*A[n-1][n-1]
def vp(N,p):
    v=0
    while N%p==0: N//=p; v+=1
    return v
rng=random.Random(1); bad=0; tot=0; hi=0
for p in [5,7,11,13]:
    for trial in range(400):
        C=rng.choice([3,4,5,7])
        g=[rng.randint(1,C) for _ in range(p)]
        # bias: force small moments sometimes by adjusting
        if trial%2:
            # make sum g divisible by p and first moment as well when possible: random search
            for _ in range(2000):
                g=[rng.randint(1,C) for _ in range(p)]
                if sum(g)%p==0: break
        if min(g)==max(g): continue
        N=norm(g,p)
        js=[j for j in range(p-1) if sum(g[t]*pow(t,j,p) for t in range(p))%p]  # 0^0=1 in python pow
        jstar=js[0] if js else None
        A=sum(g)
        ok = N>0 and (N-pow(A,p-1))%p==0 and (jstar is None or vp(N,p)==jstar)
        tot+=1; bad+= (not ok); hi+= (jstar or 0)>0
        if not ok and bad<5: print('FAIL',p,g,N,jstar,vp(N,p))
print('tot',tot,'bad',bad,'with j*>0',hi)
