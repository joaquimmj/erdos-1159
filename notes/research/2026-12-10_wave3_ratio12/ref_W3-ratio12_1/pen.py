import sympy as sp, random, flint, sys
T,m=sp.symbols('T m')
def run(p,e,seed):
    rnd=random.Random(seed)
    C1=sp.Poly(sum(rnd.randrange(p)*T**i*m**j for i in range(e+1) for j in range(e+1-i)),T,m,modulus=p)
    C2=sp.Poly(sum(rnd.randrange(p)*T**i*m**j for i in range(e) for j in range(e-i)),T,m,modulus=p)
    v1=C1*C2.diff(m)-C2*C1.diff(m); v2=C2*C1.diff(T)-C1*C2.diff(T)
    d=max(v1.total_degree(),v2.total_degree())
    # check sing count & ratios over F_p only (partial)
    E=(p-1)*(d-1)-3
    mons=[(i,j) for i in range(E+1) for j in range(E+1-i)]
    cols=[]
    for (i,j) in mons:
        h=sp.Poly(T**i*m**j,T,m,modulus=p)
        cols.append(dict(((v1*h).diff(T)+(v2*h).diff(m)).terms()))
    keys=sorted({k for c in cols for k in c})
    M=flint.nmod_mat(len(keys),len(cols),[int(cols[c].get(k,0))%p for k in keys for c in range(len(cols))],p)
    g=(e-1)*(e-2)//2
    print(p,e,'d',d,'pg',len(cols)-M.rank(),'pred',(p-1)*g,flush=True)
for p,e in [(7,3),(7,4),(11,3)]:
    run(p,e,int(sys.argv[1]))
