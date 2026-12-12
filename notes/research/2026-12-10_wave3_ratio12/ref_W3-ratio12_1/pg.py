src=open('chk.py').read().split("res=Counter()")[0]
exec(src)
import flint
d=4; e=(p-1)*(d-1)-3
mons=[(i,j) for i in range(e+1) for j in range(e+1-i)]
rows={}
cols=[]
for (i,j) in mons:
    h=sp.Poly(T**i*m**j,T,m,modulus=p)
    r=(v1*h).diff(T)+(v2*h).diff(m)
    cols.append(dict(r.terms()))
keys=sorted({k for c in cols for k in c})
Mx=flint.nmod_mat(len(keys),len(cols),[int(cols[c].get(k,0))%p for k in keys for c in range(len(cols))],p)
print('e',e,'unknowns',len(cols),'nullity',len(cols)-Mx.rank())
