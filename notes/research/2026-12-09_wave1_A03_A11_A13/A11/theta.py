import sys, ast, flint
from pg import inc
def monos(d):
    return [(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]
def theta(p,S):
    P,L=inc(p); N=len(P); Ss=set(S); s=len(S)
    ctx=flint.nmod_mpoly_ctx.get(('x','y','z'),modulus=p)
    x,y,z=ctx.gens()
    # dual arrangement: lines u.X=0 for points u in S
    F=ctx.from_dict({(0,0,0):1})
    for i in S:
        u=P[i]; F=F*(u[0]*x+u[1]*y+u[2]*z)
    f=[x**p*y-x*y**p, y**p*z-y*z**p, z**p*x-z*x**p]
    k=s-p-1
    mk=monos(k); ms=monos(s); idx={m:i for i,m in enumerate(ms)}
    cols=[]
    for fi in f:
        for m in mk:
            g=(ctx.from_dict({m:1})*fi).to_dict()
            cols.append(g)
    nr=len(ms); nc=len(cols)
    A=flint.nmod_mat(nr,nc+1,p)
    for c,g in enumerate(cols):
        for e,v in g.items(): A[idx[e],c]=int(v)
    for e,v in F.to_dict().items(): A[idx[e],nc]=int(v)
    R,rank=A.rref()
    # extract a particular solution (free vars=0)
    sol=[0]*nc; pivc=[]
    r=0
    for r in range(rank):
        c=next(c for c in range(nc+1) if int(R[r,c])!=0)
        assert c<nc, "inconsistent"
        sol[c]=int(R[r,nc])
    nm=len(mk)
    comps=[ctx.from_dict({mk[j]:sol[i*nm+j] for j in range(nm) if sol[i*nm+j]}) for i in range(3)]
    a,b,c=comps
    assert a*f[0]+b*f[1]+c*f[2]==F
    return ctx,(x,y,z),F,(a,b,c),k,P,Ss
if __name__=="__main__":
    p=int(sys.argv[1])
    for line in open(sys.argv[2]):
        S=ast.literal_eval(line)
        ctx,(x,y,z),F,(a,b,c),k,P,Ss=theta(p,S)
        # F = a f1 + b f2 + c f3 ; grad formula: Theta vector V=(b,c,a) acts as in V x P
        V=(b,c,a)
        W=[V[1]*z-V[2]*y, V[2]*x-V[0]*z, V[0]*y-V[1]*x]   # V x P
        g=W[0].gcd(W[1]).gcd(W[2])
        print('p',p,'s',len(S),'k',k,'gcd(VxP) deg',g.total_degree(), 'expected singular length',k*k+k+1)
