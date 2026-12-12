import sympy as sp
r=sp.symbols('r')
q=3*r+2; s=2*q-1; N=q**2+q+1
t3=9*r+1; t4=r*(3*r-2); t1=N-t3-t4
C=(r+1,0,4,2*r-2); E=(r,0,7,2*r-4); nC=5*r+6; nE=r-3
classes={}
classes['TC']=(1,1,0); classes['TE']=(1,0,1)
for k in range(4): classes['L3_%d'%k]=(3,k,3-k)   # k = #C
for k in range(5): classes['L4_%d'%k]=(4,k,4-k)
w={c:sp.Symbol('w_'+c) for c in classes if c[0]=='L'}
w['TC']=(r+1)*nC; w['TE']=r*nE
ms=(0,1,2)
off=lambda m:(2*r+3-m,0,3*m,r-2*m)
Z={m:sp.Symbol('Z%d'%m) for m in ms}
u={(c,m):sp.Symbol('u_%s_%d'%(c,m)) for c in classes for m in ms if not (classes[c][0]==3 and m==0)}
eqs=[]
# flags at S points
eqs.append(sum(w[c] for c in classes if classes[c][0]==3)-t3)
eqs.append(sum(w[c] for c in classes if classes[c][0]==4)-t4)
for i,ai_C,ai_E in ((3,4,7),(4,2*r-2,2*r-4)):
    eqs.append(sum(classes[c][1]*w[c] for c in classes if classes[c][0]==i)-ai_C*nC)
    eqs.append(sum(classes[c][2]*w[c] for c in classes if classes[c][0]==i)-ai_E*nE)
# pairs
eqs.append(sum(classes[c][1]*(classes[c][1]-1)*w[c] for c in classes if classes[c][0]>1)-nC*(nC-1))
eqs.append(sum(classes[c][1]*classes[c][2]*w[c] for c in classes if classes[c][0]>1)-nC*nE)
eqs.append(sum(classes[c][2]*(classes[c][2]-1)*w[c] for c in classes if classes[c][0]>1)-nE*(nE-1))
# off points
eqs.append(sum(Z.values())-(N-s))
for c,(i,kC,kE) in classes.items():
    a3sum=kC*4+kE*7; a4sum=kC*(2*r-2)+kE*(2*r-4)
    nofs=q+1-i
    c3=t3-(1 if i==3 else 0)-sum([0]) - (a3sum-(i if i==3 else 0))
    c4=t4-(1 if i==4 else 0)-(a4sum-(i if i==4 else 0))
    lst=[m for m in ms if (c,m) in u]
    eqs.append(sum(u[c,m] for m in lst)-nofs*w[c])
    eqs.append(sum((3*m-(1 if i==3 else 0))*u[c,m] for m in lst)-c3*w[c])
    eqs.append(sum((r-2*m-(1 if i==4 else 0))*u[c,m] for m in lst)-c4*w[c])
for m in ms:
    b=off(m)
    for i,bi in ((1,b[0]),(3,b[2]),(4,b[3])):
        eqs.append(sum(u[c,m] for c in classes if classes[c][0]==i and (c,m) in u)-bi*Z[m])
    eqs.append(sum(classes[c][1]*u[c,m] for c in classes if (c,m) in u)-nC*Z[m])
    eqs.append(sum(classes[c][2]*u[c,m] for c in classes if (c,m) in u)-nE*Z[m])
unk=[v for v in list(w.values())+list(Z.values())+list(u.values()) if isinstance(v,sp.Symbol)]
sol=sp.solve(eqs,unk,dict=True)
print(len(sol))
s0=sol[0]
free=[v for v in unk if v not in s0]
print('free',free)
for v in unk:
    print(v,'=',sp.factor(s0.get(v,v)))
