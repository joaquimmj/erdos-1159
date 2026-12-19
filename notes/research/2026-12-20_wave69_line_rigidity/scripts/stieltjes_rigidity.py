import random, sys
def rank_mod(M,p):
    M=[r[:] for r in M]; r=0; cols=len(M[0]) if M else 0
    for c in range(cols):
        piv=next((i for i in range(r,len(M)) if M[i][c]%p),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],p-2,p)
        M[r]=[x*inv%p for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]%p:
                f=M[i][c]; M[i]=[(a-f*b)%p for a,b in zip(M[i],M[r])]
        r+=1
    return r
def minbudget(T,p):
    # smallest a+b such that n*T'(t)^2 + rho(t)=0 on T has nonzero sol, deg n<=a, deg rho<=b, a=b or a=b+1
    Tp={t:1 for t in T}
    for t in T:
        v=1
        for u in T:
            if u!=t: v=v*(t-u)%p
        Tp[t]=v*v%p
    for tot in range(0,len(T)+2):
        a=(tot+1)//2; b=tot-a
        M=[[Tp[t]*pow(t,i,p)%p for i in range(a+1)]+[pow(t,j,p) for j in range(b+1)] for t in T]
        if rank_mod(M,p) < a+b+2: return a,b
    return None
p=int(sys.argv[1]); random.seed(1)
tau=(p-1)//3
g=next(g for g in range(2,p) if all(pow(g,(p-1)//q,p)!=1 for q in set(f for f in range(2,p) if (p-1)%f==0 and all(f%d for d in range(2,f)))))
cub=sorted(pow(g,3*i,p) for i in range(tau))
print('p',p,'tau',tau,'generic dims would need a+b+2>tau')
print('cubic coset  ',minbudget(cub,p))
print('cubic coset*2',minbudget(sorted(2*c%p for c in cub),p))
print('AP           ',minbudget(list(range(tau)),p))
for s in range(3): print('random       ',minbudget(random.sample(range(p),tau),p))
