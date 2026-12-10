import itertools, sympy as sp
mul=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
t2,t3,s2,s3,m2,m3,n2,n3,T=sp.symbols('t2 t3 s2 s3 m2 m3 n2 n3 T')
V=lambda *a: sp.Matrix(a)
P={}
P[0,0]=V(1,0,0);P[1,0]=V(0,1,0);P[0,1]=V(0,0,1);P[1,1]=V(1,1,1)
P[2,0]=V(1,t2,0);P[3,0]=V(1,t3,0)
P[0,2]=V(1,0,s2);P[0,3]=V(1,0,s3)
P[1,2]=V(1,m2,1);P[1,3]=V(1,m3,1)
P[2,1]=V(1,1,n2);P[3,1]=V(1,1,n3)
cr=lambda a,b: a.cross(b)
for x in (2,3):
    col=cr(P[x,0],P[x,1])
    for y in (2,3):
        row=cr(P[0,y],P[1,y]); P[x,y]=sp.expand(cr(row,col))
pts=[(x,y) for x in range(4) for y in range(4)]
blocks=set()
for m in range(4):
    for b in range(4): blocks.add(frozenset((x,mul[m][x]^b) for x in range(4)))
for c in range(4): blocks.add(frozenset((c,y) for y in range(4)))
assert len(blocks)==20
det=lambda a,b,c: sp.expand(sp.Matrix.hstack(P[a],P[b],P[c]).det())
eqs=[]
for B in blocks:
    for tri in itertools.combinations(sorted(B),3):
        d=det(*tri)
        if d!=0: eqs.append(d)
# inequations: params nonzero, plus a selection of non-collinear triples
ineq=[t2,t3,s2,s3,t2-t3,s2-s3,m2-m3,n2-n3,m2,m3,n2-1,n3-1,m2-1,m3-1]
non=[tri for tri in itertools.combinations(pts,3) if not any(set(tri)<=B for B in blocks)]
import random; random.seed(1)
for tri in random.sample(non,12): ineq.append(det(*tri))
rab="T*"+"*".join("("+str(e)+")" for e in ineq)+"-1"
names='t2,t3,s2,s3,m2,m3,n2,n3,T'
with open('ag24.sing','w') as f:
    f.write('ring r=0,(%s),dp;\n'%names)
    f.write('ideal I=\n'+',\n'.join([str(e) for e in eqs]+[rab]).replace('**','^')+';\n')
    f.write('option(redSB); ideal G=std(I); G;\n')
    f.write('ring rz=integer,(%s),dp; ideal I=imap(r,I); ideal G=std(I); G[1];\nquit;\n'%names)
print(len(eqs),"equations")
