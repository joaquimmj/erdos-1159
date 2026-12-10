from fractions import Fraction
import sympy as sp
q=13;N=q*q+q+1
t1,t2,t3,t4,s=sp.symbols('t1 t2 t3 t4 s')
sol=sp.solve([t1+t2+t3+t4-N, t1+2*t2+3*t3+4*t4-s*(q+1), 2*t2+6*t3+12*t4-s*(s-1)],[t1,t2,t3])
print({k:sp.expand(v) for k,v in sol.items()})
T23=lambda s: -(s*s-(4*q+5)*s+4*N)//2
print([T23(x) for x in range(20,38)], T23(19)*2, -(19*19-57*19+732), -(38*38-57*38+732))
# brute: integer nonneg spectra for each s
for S in range(15,42):
    ok=any(True for T4 in range(0,200) for _ in [0] if all(v>=0 for v in [sol[t1].subs({s:S,t4:T4}),sol[t2].subs({s:S,t4:T4}),sol[t3].subs({s:S,t4:T4})]))
    if ok: print('feasible s',S,end=';')
print()
tab={'7-26':[(4,2,1),(5,0,2)],'7-27':[(3,3,1),(4,1,2)],'7-28':[(4,0,3)],'8-28':[(3,3,0),(4,1,1)],'8-29':[(3,2,1),(4,0,2)],
'8-30':[(3,1,2)],'8-31':[(3,0,3)],'9-30':[(3,2,0),(4,0,1)],'9-31':[(2,3,0),(3,1,1)],'9-32':[(3,0,2)],'10-33':[(3,0,1)]}
for c,tys in tab.items():
    k,S=map(int,c.split('-'))
    out=('out' if (S-14)%3 else '')+('in' if (S-1)%3 else '')
    print(c,S%3,out,T23(S),[(ty,T23(S)-ty[1]-ty[2], ty[0]+ty[1]+ty[2]+k==14, ty[1]+2*ty[2]==S-1-3*k) for ty in tys])
for T4 in range(44,50):
    v={s:28,t4:T4}; print(T4, sol[t2].subs(v), sol[t3].subs(v), T4-7, 'P0 t2,t3 contrib 0,3 -> nonP0', sol[t2].subs(v)-0, sol[t3].subs(v)-3)
