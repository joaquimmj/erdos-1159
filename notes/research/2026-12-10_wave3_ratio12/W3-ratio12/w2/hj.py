from fractions import Fraction as Fr
def hj(n,q):
    b=[]; 
    while q>0:
        c=-(-n//q); b.append(c); n,q=q,c*q-n
    return b
def cval(p,q):
    q%=p; b=hj(p,q); r=len(b); qq=pow(q,-1,p)
    return r - sum(x-2 for x in b) + 2 - Fr(q+qq+2,p)
def kappa_to_c(p,k):
    # all q with (1+q)^2 = k q
    qs=[q for q in range(1,p) if ((1+q)**2-k*q)%p==0]
    return qs
if __name__=="__main__":
    for p in [5,7,11,13,101]:
        c1=cval(p,1)
        ex=sorted((cval(p,q)-c1,q) for q in range(2,p))
        print(p,"c1",c1,"min excess",ex[:3], "max",ex[-1])
