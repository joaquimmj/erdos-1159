from t4 import *
import json,sys,random
def transform_to(S,p,P0):
    # find matrix M with M*P0 = (0,0,1) roughly: choose basis completing P0
    import itertools
    for a in itertools.product(range(p),repeat=3):
        for b in itertools.product(range(p),repeat=3):
            M=sp.Matrix([a,b,list(P0)]).T  # columns a,b,P0 ; M*(0,0,1)=P0
            if sp.Matrix(M).det()%p: 
                Minv=M.inv_mod(p)
                return [norm(tuple(int(t) for t in (Minv*sp.Matrix(s))),p) for s in S]
def check(S,p):
    S=minimalize([norm(s,p) for s in S],p)
    S=transform_to(S,p,S[0])   # now (0,0,1) in S, so its dual line is w=0
    assert (0,0,1) in S
    n=len(S); comps,om,d=theta_of(S,p)
    P1,P2=affine_field(comps,p)
    L=loads(S,p)
    Faff=sp.Poly(1,x,y,modulus=p)
    for s in S:
        if s!=(0,0,1): Faff=Faff*sp.Poly(s[0]*x+s[1]*y+s[2],x,y,modulus=p)
    G=sp.groebner([P1.as_expr(),P2.as_expr()],x,y,modulus=p,order='grevlex')
    # vector space dim of quotient: count standard monomials
    lead=[sp.Poly(g,x,y,modulus=p).monoms(order='grevlex')[0] for g in G.exprs]
    std=0
    for i in range(0,4*d*d):
        for j in range(0,4*d*d):
            if not any(i>=a and j>=b for (a,b) in lead): std+=1
    # radical membership: F^k reduces to 0?
    k=1; ok=False
    Fk=Faff
    while k<=6:
        r=G.reduce(Fk.as_expr())[1]
        if sp.expand(r)==0 or sp.Poly(r,x,y,modulus=p).is_zero: ok=True;break
        Fk=Fk*Faff; k+=1
    # local orders of P=det(delta,theta) at affine rational multiple points
    bad=0; cnt=0
    dx,dy=sp.symbols('dx dy')
    for z in pts(p):
        if z[2]==0 or L[z]<2: continue
        a,b=z[0],z[1]
        Q1=sp.Poly(P1.as_expr().subs({x:a+dx,y:b+dy}),dx,dy,modulus=p)
        Q2=sp.Poly(P2.as_expr().subs({x:a+dx,y:b+dy}),dx,dy,modulus=p)
        Pd=sp.Poly(dx*Q2.as_expr()-dy*Q1.as_expr(),dx,dy,modulus=p)
        o=min(i+j for (i,j) in Pd.monoms())
        cnt+=1
        if o!=L[z]: bad+=1
    return {'n':n,'d':d,'affine_sing_mult':std,'d2d1':d*d+d+1,'all_affine_sing_on_F':ok,'k':k,'multpts_checked':cnt,'order_mismatch':bad}
if __name__=="__main__":
    for fn,p in [('/home/user/erdos-1159/results/q11_cap4.txt',11),('/home/user/erdos-1159/results/q13_cap5_illes_pisinger24.txt',13)]:
        print(fn.split('/')[-1],check(read(fn),p),flush=True)
    for fn in ['s5_4.json','s7_5.json']:
        D=json.load(open(fn)); p=D['p']
        for S in D['sols'][:3]:
            print(fn,check([tuple(s) for s in S],p),flush=True)
