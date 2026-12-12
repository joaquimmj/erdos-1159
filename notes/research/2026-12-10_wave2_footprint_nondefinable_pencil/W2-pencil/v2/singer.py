import numpy as np, itertools
def singer_D(p):
    """Perfect difference set D in Z_N, N=p^2+p+1, from a primitive cubic over F_p."""
    N=p*p+p+1
    for a,b,c in itertools.product(range(p),repeat=3):
        if c==0: continue
        # x^3 = a x^2 + b x + c ; iterate powers of x as vectors (coeff of 1,x,x^2)
        v=(1,0,0); D=[]; seen_one=False; ok=True
        order=None
        cur=v
        for i in range(1,p**3):
            c0,c1,c2=cur
            # multiply by x
            n0=(c2*c)%p; n1=(c0+c2*b)%p; n2=(c1+c2*a)%p
            cur=(n0,n1,n2)
            if cur[1]==0 and cur[2]==0:  # in F_p^*
                order=i; break
        if order!=N*(p-1) and not (order==N and False):
            # need x to have order N*(p-1) mod ... actually projective order N: x^N in F_p^*
            pass
        # projective order: smallest i with x^i in F_p^*
        if order!=N: continue
        # x^N in F_p*, check primitive-enough: we only need projective order N
        cur=(1,0,0); D=[]
        for i in range(N):
            if cur[2]==0: D.append(i)
            c0,c1,c2=cur
            cur=((c2*c)%p,(c0+c2*b)%p,(c1+c2*a)%p)
        if len(D)==p+1:
            diffs=set((x-y)%N for x in D for y in D if x!=y)
            if len(diffs)==N-1: return np.array(D)
    raise ValueError
def lines(p):
    D=singer_D(p); N=p*p+p+1
    return (D[None,:]+np.arange(N)[:,None])%N, D
if __name__=="__main__":
    for p in [2,3,5,7,11,13]:
        L,D=lines(p); print(p,D)
