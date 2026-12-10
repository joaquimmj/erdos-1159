from sympy import symbols, expand, Rational
def check(r):
    q=3*r+1; N=q*q+q+1; s=2*q+3; k=(3*r*r-3*r-4)//2
    assert (3*r*r-3*r-4)%2==0
    t=[6*r*r-3*r-2, 9*r+4, 0, 3*r*r+3*r+1]
    S=[(4*r+1,(r-2,4,0,2*r)),(2*r+4,(r,1,0,2*r+1))]
    O=[(r+2+k,(2*r-3,6,0,r-1)),(r*(6*r+5),(2*r-1,3,0,r)),(k,(2*r+1,0,0,r+1))]
    ok=True
    ok&= sum(t)==N and sum((i+1)*t[i] for i in range(4))==s*(q+1) and sum((i+1)*i*t[i] for i in range(4))==s*(s-1)
    ok&= sum(m for m,_ in S)==s and sum(m for m,_ in O)==N-s
    for m,a in S+O: ok&= min(a)>=0 and sum(a)==q+1 and m>=0
    for m,a in S: ok&= sum(i*a[i] for i in range(4))==s-1
    for m,a in O: ok&= sum((i+1)*a[i] for i in range(4))==s
    for i in range(4):
        ok&= sum(m*a[i] for m,a in S)==(i+1)*t[i]
        ok&= sum(m*a[i] for m,a in O)==(q-i)*t[i]
        for j in range(4):
            ok&= sum(m*a[i]*a[j] for m,a in S+O)==t[i]*t[j]+(q*t[i] if i==j else 0)
    for m,a in S: ok&= a[0]>=1
    return ok
print([ (r,check(r)) for r in range(4,40) if not check(r)] or "all ok", check(4))
