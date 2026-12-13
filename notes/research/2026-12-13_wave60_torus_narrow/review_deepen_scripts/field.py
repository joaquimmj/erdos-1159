import numpy as np, itertools, math
from fractions import Fraction as Fr
# field as (q, mul via logs, add table)
def prime_field(p):
    # primitive root
    fac=[f for f in range(2,p) if (p-1)%f==0 and all(f%g for g in range(2,int(f**.5)+1))]
    g=next(g for g in range(2,p) if all(pow(g,(p-1)//f,p)!=1 for f in fac))
    exp=[pow(g,k,p) for k in range(p-1)]
    add=(np.arange(p)[:,None]+np.arange(p)[None,:])%p
    return p, np.array(exp), add, 0, (lambda a:(-a)%p)
def gf3(r, poly):  # poly: coefficients of x^r = sum poly[i] x^i (mod 3)
    q=3**r
    def mulx(v):  # v tuple of r digits
        top=v[-1]; w=[0]+list(v[:-1])
        return tuple((w[i]+top*poly[i])%3 for i in range(r))
    enc=lambda v: sum(c*3**i for i,c in enumerate(v))
    v=tuple([1]+[0]*(r-1)); exp=[]
    for k in range(q-1):
        exp.append(enc(v)); v=mulx(v)
    assert len(set(exp))==q-1, "not primitive"
    dig=lambda a:[(a//3**i)%3 for i in range(r)]
    add=np.array([[enc([(x+y)%3 for x,y in zip(dig(a),dig(b))]) for b in range(q)] for a in range(q)])
    neg=lambda a: enc([(-c)%3 for c in dig(a)])
    return q, np.array(exp), add, 0, neg
def loads(F, kappas_log, t, e, B):
    q,exp,add,zero,neg=F; n=q-1
    log=np.zeros(q,dtype=int); log[exp]=np.arange(n)
    L=np.zeros((n,n),dtype=int)  # index [log alpha, log beta]
    A=np.arange(n)
    for kl in kappas_log:
        for xl in range(n):
            if (xl%e) not in B: continue
            y=exp[(kl+t*xl)%n]
            ax=exp[(A+xl)%n]            # alpha*x
            beta=add[y, np.array([neg(v) for v in ax])] if q<100 else (y-ax)%q
            ok=beta!=0
            np.add.at(L,(A[ok],log[beta[ok]]),1)
    return L
def hist(L):
    vals,c=np.unique(L,return_counts=True); return dict(zip(vals.tolist(),c.tolist()))
def model(t,e,kappa_classes,B,J=8):
    # per curve law of Y given R (R = r - class(kappa)); sigma uniform in S_t
    from math import comb, factorial
    D=[1,0]+[0]*t
    for k in range(2,t+1): D[k]=(k-1)*(D[k-1]+D[k-2])
    beta=Fr(len(B),e)
    def curve(R):
        dist={}
        tot=factorial(t)
        for f in range(0,t-1):
            w=Fr(comb(t,f)*D[t-f],tot)
            for y in range(f+1):
                dist[y]=dist.get(y,0)+w*comb(f,y)*beta**y*(1-beta)**(f-y)
        w=Fr(1,tot); cnt={}
        for xs in itertools.product(range(e),repeat=t-1):
            xt=(R-sum(xs))%e; y=sum(1 for v in list(xs)+[xt] if v in B)
            cnt[y]=cnt.get(y,0)+1
        for y,c in cnt.items(): dist[y]=dist.get(y,0)+w*Fr(c,e**(t-1))
        return dist
    tot={}
    for r in range(e):
        law={0:Fr(1)}
        for kc in kappa_classes:
            c=curve((r-kc)%e); new={}
            for a,pa in law.items():
                for b,pb in c.items(): new[a+b]=new.get(a+b,0)+pa*pb
            law=new
        for k,v in law.items(): tot[k]=tot.get(k,0)+v/e
    return tot
def fmom(law,j):
    return sum(P*math.perm(L,j) for L,P in law.items())
def S(law,J): return sum((-1)**i*fmom(law,i)/math.factorial(i) for i in range(J+1))
def report(name,F,t,e,klogs,B):
    q=F[0]; L=loads(F,klogs,t,e,B); h=hist(L); n=(q-1)**2
    emp={k:Fr(v,n) for k,v in h.items()}
    nu=model(t,e,[k%e for k in klogs],B)
    print(f"{name:28s} q={q} t={t} e={e} hist={h} P0={float(emp.get(0,0)):.4f} nu0={float(nu.get(0,0)):.4f} "
          f"S4={float(S(emp,4)):.3f}/{float(S(nu,4)):.3f} S6={float(S(emp,6)):.3f}/{float(S(nu,6)):.3f}")
    return h
F9=gf3(2,[1,1])  # x^2 = x+1 ? check primitive
F27=gf3(3,[2,0,1])
for F,nm in ((F9,"q=9"),(F27,"q=27")):
    q=F[0]; n=q-1; half=n//2  # log(-1)=n/2
    report(nm+" y=+-x^2",F,2,1,[0,half],{0})
    report(nm+" y=x^3,gx^3",F,3,1,[0,1],{0})
    report(nm+" y=+-x^3",F,3,1,[0,half],{0})
    if q==27:
        h5=report(nm+" y=+-x^5",F,5,1,[0,half],{0})
        report(nm+" y=+-x^7 (2,7)?",F,7,1,[0,half],{0})
for p in (31,211,1009):
    F=prime_field(p); n=p-1; half=n//2
    report(f"p={p} y=+-x^2",F,2,1,[0,half],{0})
    report(f"p={p} y=+-x^3",F,3,1,[0,half],{0})
    report(f"p={p} y=+-x^5",F,5,1,[0,half],{0})
    if p in (31,1009):
        report(f"p={p} e=3 9 aligned conics",F,2,3,[3*k for k in range(9)],{0})
        report(f"p={p} e=3 9 spread conics",F,2,3,list(range(9)),{0})
