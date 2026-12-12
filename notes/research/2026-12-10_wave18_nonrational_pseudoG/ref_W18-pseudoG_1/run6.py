def rank(rows,p):
    rows=[r[:] for r in rows]; rk=0; n=len(rows[0]) if rows else 0
    for c in range(n):
        piv=next((i for i in range(rk,len(rows)) if rows[i][c]%p),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]
        t=pow(rows[rk][c],p-2,p); rows[rk]=[x*t%p for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]:
                f=rows[i][c]; rows[i]=[(x-f*y)%p for x,y in zip(rows[i],rows[rk])]
        rk+=1
    return rk
for p in [5,7,11,13]:
    # Radon: rows = affine points, vectors over lines (m,c)
    rad=[[1 if (b-m*a-c)%p==0 else 0 for m in range(p) for c in range(p)] for a in range(p) for b in range(p)]
    rR=rank(rad,p)
    cons=[[pow(m,j,p)*pow(c,k,p)%p if True else 0 for m in range(p) for c in range(p)] for j in range(p) for k in range(p) if j+k<=p-2]
    # fix 0^0=1 (python pow(0,0)=1 ok)
    rc=rank(cons,p)
    # check radon rows satisfy constraints
    ok=all(sum(x*y for x,y in zip(r,cn))%p==0 for r in rad for cn in cons)
    print(p,'radon rank',rR,'constraints rank',rc,'solution dim',p*p-rc,'p(p+1)/2',p*(p+1)//2,'image in solspace',ok)
