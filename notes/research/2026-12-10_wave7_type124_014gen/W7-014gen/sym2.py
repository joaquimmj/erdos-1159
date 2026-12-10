from sympy import *
q,j,v=symbols('q j v')
N=q**2+q+1
def stats(vv):
    u=N-vv; t4=vv*(vv-1)/12; M1=t4*(q-3); Phi=vv**2-(4*q+5)*vv+4*N
    m=factor(M1/u); var=factor(vv*(vv-1)*(3*q+4-vv)*Phi/144/u**2)
    return u,m,var,factor(Phi/4)
for vv in [3*q+4-3*j]:
    u,m,var,t0=stats(vv)
    print('u',factor(u),'\nm',m,'\nm apart', apart(m,q),'\nvar',var,'\nt0',t0)
    print('amin', simplify((vv-q-1)/3))
