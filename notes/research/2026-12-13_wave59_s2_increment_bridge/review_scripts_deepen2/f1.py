import numpy as np, random
from gf import make_field
for p in [7,11]:
    q3,add,mul=make_field(p,3); N=p*p+p+1
    # log table: find generator
    for g in range(2,q3):
        a=1;o=0
        while True:
            a=mul[a,g];o+=1
            if a==1:break
        if o==q3-1:break
    exp=[1]
    for _ in range(q3-2): exp.append(int(mul[exp[-1],g]))
    log={a:i for i,a in enumerate(exp)}
    # trace: F_p-component? use linear functional 'first digit' composed with multiplication: lines = {x: c0(a*x)=0}
    # c0 is an F_p-linear functional, nondegenerate pairing (a,x)->c0(a x); point classes = log mod N
    inc=np.zeros((N,N),dtype=np.int8)
    for i in range(N):
        a=exp[i]
        for j in range(N):
            x=exp[j]
            if mul[a,x]%p==0: inc[i,j]=1
    assert (inc.sum(1)==p+1).all()
    rng=random.Random(p); worst=0; worstF2=9
    divs=[d for d in range(2,N) if N%d==0]
    for trial in range(6):
        S=rng.sample(range(N),rng.randrange(N//8,N//2)); Sv=np.zeros(N);Sv[S]=1
        L=inc@Sv; Lbar=L.mean()
        for d in divs:  # subgroup of order d: shifts by multiples of N/d
            sh=N//d
            PL=np.mean([np.roll(L,-k*sh) for k in range(d)],axis=0)  # line i -> line i+k*sh (shift acts on lines as on points)
            EH=np.mean([ (Sv*np.roll(Sv,-k*sh)).sum() for k in range(d)])/len(S)
            lhs=((PL-Lbar)**2).sum()/((L-Lbar)**2).sum(); rhs=(EH-len(S)/N)/(1-len(S)/N)
            worst=max(worst,abs(lhs-rhs))
            f=np.mean([np.roll(Sv,-k*sh) for k in range(d)],axis=0)
            th=EH/2; cnt=((f>=th)&(Sv>0)).sum(); bnd=(EH-th)*len(S)/(1-th)
            if bnd>0: worstF2=min(worstF2,cnt/bnd)
    print(f"p={p} N={N} subgroups={divs} max|F1 err|={worst:.2e} min F2 ratio={worstF2:.3f}")
