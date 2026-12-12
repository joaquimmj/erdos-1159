from t1help import *
x,y=sp.symbols('x y')
def affine_field(comps,p):
    # homogeneous theta=(A,B,C) on (u,v,w); affine chart w=1: vector field (A-uC, B-vC) at w=1
    A,B,C=comps
    P1=sp.Poly(sp.expand((A-u*C).subs({u:x,v:y,w:1})),x,y,modulus=p)
    P2=sp.Poly(sp.expand((B-v*C).subs({u:x,v:y,w:1})),x,y,modulus=p)
    return P1,P2
def apply(P1,P2,f):
    return P1*f.diff(x)+P2*f.diff(y)
def pclosed(comps,p):
    P1,P2=affine_field(comps,p)
    # theta^p (x) and theta^p (y)
    fx=sp.Poly(x,x,y,modulus=p); fy=sp.Poly(y,x,y,modulus=p)
    for i in range(p):
        fx=apply(P1,P2,fx); fy=apply(P1,P2,fy)
    # theta^p = fx d/dx + fy d/dy ; check wedge with theta
    W=fx*P2-fy*P1
    return W.is_zero, fx.total_degree(), W.total_degree()
def ptriangle(p):
    sq=set((t*t)%p for t in range(0,p))
    S=[]
    for s in sq:
        S.append(norm((0,1,-s),p)); S.append(norm((-s,0,1),p)); S.append(norm((1,-s,0),p))
    return list(set(S))
if __name__=="__main__":
 for p in [7,11,13]:
     S=ptriangle(p); L=loads(S,p)
     print('ptriangle p',p,'n',len(S),'minload',min(L.values()),'cap',max(L.values()))
     comps,om,d=theta_of(S,p)
     print(' theta',[sp.factor(c) for c in comps])
     print(' pclosed',pclosed(comps,p))
 for fn,p in [('/home/user/erdos-1159/results/q11_cap4.txt',11),('/home/user/erdos-1159/results/q13_cap5_illes_pisinger24.txt',13)]:
     S=[norm(s,p) for s in read(fn)]
     comps,om,d=theta_of(S,p)
     print(fn.split('/')[-1],'pclosed',pclosed(comps,p))
