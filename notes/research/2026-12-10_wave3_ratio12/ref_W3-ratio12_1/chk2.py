src=open('chk.py').read().split("res=Counter()")[0]
exec(src)
# 2-secant graph on S minus Q... use full S: need l_P for all P; Q0 is at infinity (0,1,0)-> not affine. Use aff points + Q0.
twos=[L for li,L in enumerate(Lines) if ld[li]==2]
par={i:i for i in S}
def f(x):
    while par[x]!=x: x=par[x]
    return x
E=[]
for L in twos:
    a,b=[i for i in L if i in S]; E.append((a,b)); par[f(a)]=f(b)
from collections import defaultdict
cc=defaultdict(list)
for i in S: cc[f(i)].append(i)
comps=list(cc.values())
print([len(c) for c in comps],[sum(1 for a,b in E if a in c) for c in comps])
# affine coords map
def affc(i):
    w=M*sp.Matrix(P[i]); z=int(w[2])%p
    return None if z==0 else (int(w[0])*pow(z,p-2,p)%p,int(w[1])*pow(z,p-2,p)%p)
def lineP(i):
    c=affc(i)
    if c is None: return sp.Integer(1)  # Q0: line at infinity in dual chart
    a,b=c; return T+a*m-b
Cs=[sp.Poly(sp.prod([lineP(i) for i in c]),T,m,modulus=p) for c in comps]
def vapp(f): return v1*f.diff(T)+v2*f.diff(m)
for i in range(4):
  for j in range(i+1,4):
    print(i,j,(Cs[j]*vapp(Cs[i])-Cs[i]*vapp(Cs[j])).is_zero, Cs[i].total_degree(),Cs[j].total_degree())
# p-closedness
fT=sp.Poly(T,T,m,modulus=p); fm=sp.Poly(m,T,m,modulus=p)
for _ in range(p): fT=vapp(fT); fm=vapp(fm)
w=(fT*v2-fm*v1)
print('vp wedge v zero:',w.is_zero)
q1=sp.div(fT,v1); q2=sp.div(fm,v2)
print('fT/v1',q1[1].is_zero,q1[0].total_degree(),'fm/v2',q2[1].is_zero, q1[0]==q2[0], q1[0].as_expr() if q1[0].total_degree()<3 else '')
