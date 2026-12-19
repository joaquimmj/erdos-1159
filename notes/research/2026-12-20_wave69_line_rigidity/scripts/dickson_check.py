import sys
p=int(sys.argv[1])
def tprime(T,b):
    v=1
    for u in T:
        if u!=b: v=v*(b-u)%p
    return v
# Dickson-type: roots x=y+1/y with y^(2m) = -1, y in F_p or in norm-1 torus
for m in range(2,p):
    if (p-1)%(2*m) and (p+1)%(2*m): continue
    # find roots x in F_p of D_m(x,1): use recurrence D_0=2,D_1=x,D_n=x D_{n-1}-D_{n-2}
    roots=[]
    for x in range(p):
        a,b=2,x
        for _ in range(m-1): a,b=b,(x*b-a)%p
        if (b if m>=1 else a)%p==0: roots.append(x)
    if len(roots)!=m: continue
    vals=set((b*b-4)*tprime(roots,b)**2%p for b in roots)
    print('p',p,'m',m,'|T|',len(roots),'values of (b^2-4)T\'(b)^2 on T:',vals)
