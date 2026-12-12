# Check: image of non-vertical Radon transform mod p == {e : sum e(m,c) m^j c^k = 0 for j+k<=p-2}, dims p(p+1)/2.
def rank(M,p):
    M=[r[:] for r in M]; rk=0; cols=len(M[0]) if M else 0
    for c in range(cols):
        piv=None
        for i in range(rk,len(M)):
            if M[i][c]%p: piv=i;break
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]; iv=pow(M[rk][c],p-2,p)
        M[rk]=[x*iv%p for x in M[rk]]
        for i in range(len(M)):
            if i!=rk and M[i][c]%p:
                f=M[i][c]; M[i]=[(x-f*y)%p for x,y in zip(M[i],M[rk])]
        rk+=1
    return rk
for p in [5,7,11,13]:
    idx=lambda m,c: m*p+c
    rad=[]
    for a in range(p):
        for b in range(p):
            v=[0]*(p*p)
            for m in range(p): v[idx(m,(b-a*m)%p)]=1
            rad.append(v)
    cond=[]
    for j in range(p-1):
        for k in range(p-1-j):
            cond.append([pow(m,j,p)*pow(c,k,p)%p if (j or m) and (k or c) else (1 if (j==0 and k==0) else (pow(m,j,p) if k==0 else pow(c,k,p))) for m in range(p) for c in range(p)])
    # fix 0^0=1 convention explicitly
    cond=[[ (pow(m,j,p) if j else 1)*(pow(c,k,p) if k else 1)%p for m in range(p) for c in range(p)] for j in range(p-1) for k in range(p-1-j)]
    rr=rank(rad,p); rc=rank(cond,p)
    inside=all(sum(x*y for x,y in zip(r,cv))%p==0 for r in rad for cv in cond)
    print(p,'rank Radon',rr,'p(p+1)/2',p*(p+1)//2,'#cond',len(cond),'rank cond',rc,'solution dim',p*p-rc,'image inside',inside)
