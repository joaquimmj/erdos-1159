import numpy as np, singer
rng=np.random.default_rng(5)
for p in [7,11,13]:
    D=singer.singer(p); N=p*p+p+1; q=p
    A=np.zeros((N,N),int)
    for t in range(N): A[t,(D+t)%N]=1
    # T3
    assert (A.T@A==q*np.eye(N,dtype=int)+1).all()
    sv=np.linalg.svd(A.astype(float),compute_uv=False); print(p,"sv",sv[0],sv[1],sv[-1],np.sqrt(q))
    for s in [5,q,2*q,N//2]:
        S=rng.choice(N,s,replace=False); x=np.zeros(N); x[S]=1
        L=A@x; mu=s*(q+1)/N
        e1=((L-mu)**2).sum(); e2=q*s*(N-s)/N
        Sh=np.fft.fft(x); bnd=np.sqrt(q)/N*np.abs(Sh[1:]).sum()
        # T2 attainment with phase-replaced D
        Dh=np.fft.fft(np.isin(np.arange(N),D).astype(float))
        # L(t)=sum_d x[d+t] => Lhat = Shat * conj(Dhat)
        Lh=np.fft.fft(L); assert np.allclose(Lh,Sh*np.conj(Dh))
        w=np.ones(N,complex); prod=Sh*np.conj(Dh)
        w[1:]=np.where(np.abs(prod[1:])>1e-9, np.conj(prod[1:])/np.maximum(np.abs(prod[1:]),1e-300),1)
        g=np.fft.ifft(prod*w); 
        print(" s",s,"T1",round(e1,6),round(e2,6),"|maxdev|",round(np.abs(L-mu).max(),3),"bnd",round(bnd,3),">=",round(np.sqrt(q)*(1-s/N),3),"g0-mu",round(g[0].real-mu,3),"imag",round(np.abs(g.imag).max(),9))
        # T4 check: E = lines met by T=S (all lines with load>=1)
        E=np.where(L>=1)[0]; d=(q+1)*s/N
        if d<1: print("  T4 |E|",len(E),"<= bound",round(q*s/(1-d)**2,1))
    # T3 converse sanity: random integer vector not of this form fails
