import sympy as sp, math
a,s,n=sp.symbols('a s n')
N=n**2+n+1; r=s-a
D=-sp.Rational(1,2)*(s**2-(4*n+5)*s+4*N)
l2=a*(a-1)/2; l1=a*(n+2-a); l0=N-l1-l2
psi=4*r*(n+1)-r*(r-1)-6*l2-4*l0
print(sp.simplify(psi-(-6*a**2+(2*s+4)*a+2*D)))
for nn in [5,7,11,13,16,17,19,23,29,31,37,53,79]:
    best=None
    for ss in range(1,4*nn*nn):
        DD=-(ss*ss-(4*nn+5)*ss+4*(nn*nn+nn+1))/2
        if DD<0: continue
        A=((ss+2)+math.sqrt((ss+2)**2+48*DD))/6
        best=max(best or 0,math.floor(A+1e-9))
    print(nn,best, 2*nn/3+math.sqrt(6*nn)/3)
