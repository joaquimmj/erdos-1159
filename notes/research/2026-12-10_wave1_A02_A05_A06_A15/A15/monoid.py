from t4 import *
import itertools, random
T,Mv,c=sp.symbols('T M c')
def chart(S,p,P,ell):
    # projective map sending P->(0,1,0), and line ell (through P) -> z=0.
    # pick two more points on ell? Build matrix A with A*P=(0,1,0), A^{-T} ell ~ (0,0,1)
    # choose basis: columns of A^{-1}: e1 (point on ell not P), e2 = P, e3 = point not on ell
    q=[z for z in pts(p) if (z[0]*ell[0]+z[1]*ell[1]+z[2]*ell[2])%p==0 and z!=P][0]
    r=[z for z in pts(p) if (z[0]*ell[0]+z[1]*ell[1]+z[2]*ell[2])%p!=0][0]
    B=sp.Matrix([q,P,r]).T
    A=B.inv_mod(p)
    return A
def QS(S,p,P,ell):
    A=chart(S,p,P,ell)
    img=[norm(tuple(int(t)%p for t in A*sp.Matrix(s)),p) for s in S]
    aff=[(s[0],s[1]) for s in img if s[2]!=0]
    assert len(aff)==len(S)-1
    R=sp.Poly(1,T,Mv,modulus=p)
    for (a,b) in aff: R=R*sp.Poly(T+Mv*a-b,T,Mv,modulus=p)
    Fp=sp.Poly(T**p-T,T,Mv,modulus=p)
    Qp,rem=sp.div(R,Fp)
    Sp_,rem2=sp.div(rem,sp.Poly(Mv**p-Mv,T,Mv,modulus=p))
    assert rem2.is_zero
    return A,aff,Qp,Sp_
def test(S,p,trials=5):
    S=minimalize([norm(s,p) for s in S],p); L=loads(S,p); n=len(S); d=n-p-1
    out=[]
    Ys=[Y for Y in pts(p) if Y not in S]
    random.seed(0); random.shuffle(Ys)
    for Y in Ys[:trials]:
        tang=[l for l in pts(p) if L[l]==1 and (Y[0]*l[0]+Y[1]*l[1]+Y[2]*l[2])%p==0]
        if not tang: continue
        ell=tang[0]
        P=[s for s in S if (s[0]*ell[0]+s[1]*ell[1]+s[2]*ell[2])%p==0][0]
        A,aff,Qp,Sp_=QS(S,p,P,ell)
        Yi=norm(tuple(int(t)%p for t in A*sp.Matrix(Y)),p)  # should be (1,m,0)
        assert Yi[2]==0 and Yi[0]!=0; m=(Yi[1]*pow(Yi[0],p-2,p))%p
        q=sp.Poly(Qp.as_expr().subs({T:c,Mv:m}),c,modulus=p)
        s_=sp.Poly(Sp_.as_expr().subs({T:c,Mv:m}),c,modulus=p)
        comps=[s_, sp.Poly(m*s_.as_expr()+c*q.as_expr(),c,modulus=p), q]
        g=sp.gcd(sp.gcd(comps[0],comps[1]),comps[2])
        red=[sp.div(x_,g)[0] for x_ in comps]
        e=max(x_.degree() for x_ in red)
        # loads of lines through Y
        lines=[l for l in pts(p) if (Y[0]*l[0]+Y[1]*l[1]+Y[2]*l[2])%p==0]
        xs=[L[l] for l in lines]
        bound=1+sum(max(x-2,0) for x in xs)
        # check tangency points: for each tangent y=m x+cc (affine), point should equal param image
        ok=True
        for cc in range(p):
            pts_on=[(a,b) for (a,b) in aff if (b-m*a-cc)%p==0]
            if len(pts_on)==1:
                vals=[int(x_.eval(cc))%p for x_ in red]
                a,b=pts_on[0]
                if vals[2]==0 or (vals[0]*pow(vals[2],p-2,p))%p!=a or (vals[1]*pow(vals[2],p-2,p))%p!=b: ok=False
        out.append({'Y':Y,'deg_CY':e,'bound 1+sum(x-2)+':bound,'r_Y':sum(1 for x in xs if x>=2),'loads':sorted(xs),'interp_ok':ok})
    return out
if __name__=="__main__":
    import random
    for fn,p in [('/home/user/erdos-1159/results/q11_cap4.txt',11),('/home/user/erdos-1159/results/q13_cap5_illes_pisinger24.txt',13)]:
        for r in test(read(fn),p,4): print(fn.split('/')[-1],r)
