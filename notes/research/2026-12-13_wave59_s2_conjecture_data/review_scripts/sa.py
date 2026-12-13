import sys; sys.path.insert(0,'.')
from rv import *
p,r=int(sys.argv[1]),int(sys.argv[2])
q,F,add,mul,inv,pts,idx,inc=plane(p,r)
cube=lambda x: mul(x,mul(x,x))
sq={mul(x,x) for x in F if x}; nu=next(a for a in F if a and a not in sq)
# affine point (x,y) = (1,x,y); vertical direction V=(0,0,1) [y-direction], horizontal H=(0,1,0)
S={idx[(1,x,cube(x))] for x in F}|{idx[(1,x,mul(nu,cube(x)))] for x in F}|{idx[(0,0,1)]}
x=np.zeros(len(pts),dtype=np.int64); x[list(S)]=1; load=inc.astype(np.int64)@x
print('q',q,'s',len(S),'load range',load.min(),load.max())
D=[j for j in range(len(pts)) if load[j] in (2,3)]
print('|D|',len(D),'3q-2',3*q-2)
O=idx[(1,0,0)];V=idx[(0,0,1)];H=idx[(0,1,0)]
pencil=lambda P:{j for j in range(len(pts)) if inc[j,P]}
linf=next(j for j in pencil(V)&pencil(H)); y0=next(j for j in pencil(H)&pencil(O))
pred=(pencil(V)|pencil(H)|pencil(O))-{linf,y0}
print('Lemma2a matches:',set(D)==pred)
t3=tau(inc,D,3); print('tau3',t3,'|D|+tau3-4q',len(D)+t3[0]-4*q,'sigma3',len(D)+t3[0]-3.5*(q+1))
