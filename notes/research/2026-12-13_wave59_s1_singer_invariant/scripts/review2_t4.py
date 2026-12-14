from sympy import divisors, n_order
p=3
for r in range(1,13):
    q=p**r; N=q*q+q+1
    pairs=[]
    for m in divisors(N):
        d=N//m
        if min(m,d)<20: continue
        o=n_order(p,m)
        pure=any(pow(p,i,m)==m-1 for i in range(o))
        lift=any((p**(3*s)-1)%m==0 for s in divisors(r) if s<r)
        sub=any(((q-1)*d)%(p**t-1)==0 for t in divisors(3*r) if r%t!=0 and t<3*r)
        pairs.append((m,d,pure,lift,sub))
    unfl=[x[:2] for x in pairs if not any(x[2:])]
    print(r, len(pairs), "unflagged:", unfl[:6])
