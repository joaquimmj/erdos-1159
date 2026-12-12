def rank_mod(M,p):
    M=[r[:] for r in M]; r=0; nc=len(M[0])
    for c in range(nc):
        piv=next((i for i in range(r,len(M)) if M[i][c]%p),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],-1,p); M[r]=[x*inv%p for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%p:
                f=M[i][c]; M[i]=[(x-f*y)%p for x,y in zip(M[i],M[r])]
        r+=1
    return r
for p in [3,5,7,11,13]:
    rows=[[1 if (b-a*y-c)%p==0 else 0 for a in range(p) for b in range(p)] for y in range(p) for c in range(p)]
    print(p,rank_mod(rows,p),p*(p+1)//2)
