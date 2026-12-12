from sympy import *
q,v,k=symbols('q v k')
N=q**2+q+1; r=(v-1)/3; t4=v*(v-1)/12; u=N-v
M1=t4*(q-3); D=t4*(t4-1)/2 - v*r*(r-1)/2; M2=2*D; S2=M2+M1
var_u=factor(expand(S2*u-M1**2))   # u*sum a^2 - (sum a)^2 = u^2 Var
print('u^2 Var =',var_u)
intk=factor(expand(S2-(2*k+1)*M1+k*(k+1)*u))
print('sum (a-k)(a-k-1)=',collect(expand(S2-(2*k+1)*M1+k*(k+1)*u),k))
Phi=v**2-(4*q+5)*v+4*N
print(factor(var_u/ Phi) )
