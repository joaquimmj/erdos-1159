import sys, math, random
from excess import analyse, allpts, norm, dot
def redei(p,k):
    # graph of x^k plus determined directions on line at infinity (z=0); points (x, f(x),1), directions (1,m,0) / (0,1,0)
    f=lambda x: pow(x,k,p)
    U=[(x,f(x),1) for x in range(p)]
    D=set()
    for a in range(p):
        for b in range(a+1,p):
            D.add((f(b)-f(a))*pow(b-a,p-2,p)%p)
    B=U+[(1,m,0) for m in D]
    return B
def minimalize(p,B):
    P=allpts(p); B=[norm(b,p) for b in B]
    changed=True
    while changed:
        changed=False
        for b in list(B):
            Bt=[c for c in B if c!=b]
            if all(any(dot(c,l,p)==0 for c in Bt) for l in P): B=Bt; changed=True; break
    return B
for p in [11,13,17,19]:
    for k in range(2,p-1):
        B=minimalize(p,redei(p,k))
        s=len(B)
        if s>2*p-1 or s==p+1: continue
        try:
            G,fac,cap,d=analyse(p,B,0,verbose=False)
        except Exception as e:
            print("err",p,k,e); continue
        degs=sorted([f.total_degree() for f,e in fac[1] for _ in range(e)])
        print(f"p={p} k={k} s={s} d={d} cap={cap} component degrees={degs} bound 0.618sqrt(p)={0.618*math.sqrt(p):.2f}")
