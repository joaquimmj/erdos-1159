import itertools, sys, subprocess, sympy as sp
from conicmodel import irr_cubic
q=int(sys.argv[1]); c0,c1,c2=irr_cubic(q)
def mul(u,v):
    r=[0]*5
    for i in range(3):
        for j in range(3): r[i+j]+=u[i]*v[j]
    for k in (4,3):
        t=r[k]; r[k]=0; r[k-1]-=t*c2; r[k-2]-=t*c1; r[k-3]-=t*c0
    return tuple(x%q for x in r[:3])
def pw(u,e):
    res=(1,0,0)
    while e:
        if e&1: res=mul(res,u)
        u=mul(u,u); e>>=1
    return res
def tr(x): 
    y=pw(x,q); z=pw(y,q); return (x[0]+y[0]+z[0])%q
def norm(u):
    for x in u:
        if x%q: inv=pow(x,q-2,q); return tuple((y*inv)%q for y in u)
pts=sorted({norm(u) for u in itertools.product(range(q),repeat=3) if any(u)})
sq={x*x%q for x in range(1,q)}
# get F polynomial from quartic.py
a,b,c=sp.symbols('a b c')
bad=0;tot=0
for z in pts[:12]:
    out=subprocess.run(["python3","quartic.py",str(q)]+[str(t) for t in z],capture_output=True,text=True).stdout
    Fs=out.split("F=")[1].split("\n")[0]; F=sp.lambdify((a,b,c),sp.sympify(Fs))
    for r in pts:
        V=[u for u in pts if tr(mul(r,u))==0]
        prods=set(); conic=False
        for i in range(len(V)):
            for j in range(i,len(V)):
                w=norm(mul(V[i],V[j]))
                if w==z:
                    if i==j: conic=True
                    else: prods.add((i,j))
        cls= 1 if conic else (0 if prods else 2)
        val=(-F(*r))%q
        e= 0 if val==0 else (1 if val in sq else -1)
        exp={1:0,0:1,2:-1}[cls]
        tot+=1; bad+= (e!=exp)
print("q",q,"checked",tot,"mismatch",bad)
