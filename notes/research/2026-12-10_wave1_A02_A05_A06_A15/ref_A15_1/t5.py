from chk import *
def ugcd(a,b,p):
    def trim(x):
        x=[c%p for c in x]
        while x and x[-1]==0: x.pop()
        return x
    a,b=trim([int(t) for t in a]),trim([int(t) for t in b])
    while b:
        # a mod b
        a=a[:]; inv=pow(b[-1],p-2,p)
        while len(a)>=len(b):
            f=a[-1]*inv%p; sh=len(a)-len(b)
            for i,c in enumerate(b): a[sh+i]=(a[sh+i]-f*c)%p
            a=trim(a)
        a,b=b,a
    return a
def run(S,p,name):
    P=pts(p); S=[norm(s,p) for s in S]; L=loads(S,p,P); n=len(S); d=n-p-1
    B,ms=logder(S,p,d,P); m=len(ms)
    # theta: any non-Euler basis element; test via cross product nonzero generically
    import numpy as np
    stats=[];bad=0;offline=0
    for b in B:
        comps=[b[i*m:(i+1)*m] for i in range(3)]
        Y0=[Y for Y in P if Y not in S][0]
        u,v,_=line_basis(Y0,P,p); th=theta_on_line(comps,ms,u,v,p)
        z=[[int(u[i]),int(v[i])] for i in range(3)]
        cr=[ [(a-b)%p for a,b in itertools.zip_longest(upoly_mul(z[(i+1)%3],th[(i+2)%3],p),upoly_mul(z[(i+2)%3],th[(i+1)%3],p),fillvalue=0)] for i in range(3)]
        if any(any(c) for c in cr): theta=[[int(t) for t in c] for c in comps]; break
    for Y in P:
        if Y in S: continue
        u,v,on=line_basis(Y,P,p)
        th=theta_on_line(theta,ms,u,v,p)
        z=[[int(u[i]),int(v[i])] for i in range(3)]
        cr=[[(a-b)%p for a,b in itertools.zip_longest(upoly_mul(z[(i+1)%3],th[(i+2)%3],p),upoly_mul(z[(i+2)%3],th[(i+1)%3],p),fillvalue=0)] for i in range(3)]
        g=ugcd(ugcd(cr[0],cr[1],p),cr[2],p)
        # homogeneous degree d+1; gcd may also absorb infinity: degree e = d+1 - (deg g) - (common order at infinity)
        degs=[max([j for j,c in enumerate(x) if c%p]+[-1]) for x in cr]
        inf_common=d+1-max(degs)
        e=d+1-(len(g)-1)-inf_common
        bound=1+sum(max(L[l]-2,0) for l in on)
        stats.append((e,bound))
        if e>bound: bad+=1
        # check image of tangent parameter is the S point on that line
        for t0 in range(p):
            zz=norm(tuple(u[i]+t0*v[i] for i in range(3)),p)
            if L[zz]==1:
                val=[sum(c*pow(t0,j,p) for j,c in enumerate(x))%p for x in cr]
                if not any(val): offline+=1; continue
                Pt=norm(val,p)
                if Pt not in S or dot(Pt,zz,p): offline+=1
    print(name,'Ys',len(stats),'e>bound',bad,'e<bound count',sum(1 for e,b in stats if e<b),'tangent-image failures',offline,'max e',max(e for e,b in stats))
R='/home/user/erdos-1159/results/'
run(read(R+'q11_cap4.txt'),11,'klein'); run(read(R+'q13_cap5_illes_pisinger24.txt'),13,'IP24'); run(triangle(11),11,'tri11')
