from t1help import *
for fn,p in [('/home/user/erdos-1159/results/q11_cap4.txt',11),('/home/user/erdos-1159/results/q13_cap5_illes_pisinger24.txt',13)]:
    S=[norm(s,p) for s in read(fn)]
    comps,om,d=theta_of(S,p)
    g=sp.gcd(sp.gcd(om[0],om[1]),om[2])
    print(fn.split('/')[-1],'d',d,'gcd',g.as_expr())
    L=loads(S,p)
    sing=[]
    for z in pts(p):
        val=[o.eval({u:z[0],v:z[1],w:z[2]}) % p for o in om]
        if all(x==0 for x in val): sing.append(z)
    # z here is a point of the dual plane = a line of original; loads L keyed by line coords (same tuple)
    xs=collections.Counter(L[z] for z in sing)
    print(' rational singular points by load',sorted(xs.items()),' total mult points',sum(1 for z in L if L[z]>=2))
