# exact: z is determined by count + first + second moment identities (rank check over Q), q=11,s=19,x=witness
from fractions import Fraction as Fr
import sympy as sp
q=11; t={1:90,2:15,3:4,4:24}
x={(4,3,0,5):6,(5,1,1,5):12,(6,0,0,6):1}
P=[(5,7,0,0),(6,5,1,0),(7,3,2,0),(8,1,3,0),(7,4,0,1),(8,2,1,1),(9,0,2,1),(9,1,0,2)]
rows=[];rhs=[]
rows.append([1]*8); rhs.append(q*q+q+1-19)
for i in range(1,5):
    rows.append([b[i-1] for b in P]); rhs.append((q+1)*t[i]-sum(a[i-1]*c for a,c in x.items()))
    for j in range(i,5):
        rows.append([b[i-1]*b[j-1] for b in P]); rhs.append(t[i]*t[j]+(q*t[i] if i==j else 0)-sum(a[i-1]*a[j-1]*c for a,c in x.items()))
A=sp.Matrix(rows); b=sp.Matrix(rhs)
print('rank',A.rank(),'aug',A.row_join(b).rank())
sol=sp.linsolve((A,b)); print(sol)
