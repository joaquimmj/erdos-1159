import sys,pickle
sys.path.insert(0,'/home/user/erdos-1159/src')
from gen_cube import plane,norm
from collections import Counter
import canon
p=13
pts,idx,lines=plane(p); n=len(pts)
pl=[[] for _ in range(n)]
for j,L in enumerate(lines):
    for i in L: pl[j and 0 or 0] if False else pl[i].append(j)
canon.setup(lines)
lid=lambda u: idx[norm(u,p)]
fpts={'P':idx[(0,0,1)],'Q':idx[(1,0,0)],'R':idx[norm((1,0,1),p)]}
flines={'L0':lid((1,0,0)),'L1':lid((0,1,0)),'M1':lid((0,0,1)),'L2':lid((1,p-1,0))}
pencil={0:4,1:4,4:4,5:4,6:4,7:4,8:4,9:4,10:4,11:4,12:4,2:1,3:1}
def plabel(x):
    a,b,c=pts[x]
    if (a,b)==(0,0): return 'P'
    if a==0: return 'T'   # on L0 (tangent)
    mu=b*pow(a,-1,p)%p
    return {4:'F',1:'T'}[pencil[mu]]
cls=[]
for line in open(sys.argv[1]):
    f=line.split(); cls.append([int(x) for x in f[1:-1]])
cls=[c for c in cls if len(c)<=int(sys.argv[2])]
full=Counter(); bare=Counter()
for c in cls:
    full[canon.canon(c,lines,pl,fpts,flines,plabel)]+=1
    bare[canon.canon(c,lines,pl,{},{},None,frame=False)]+=1
pickle.dump((cls,full,bare),open(sys.argv[3],'wb'))
for nm,C in (('full',full),('bare',bare)):
    tot=sum(C.values()); top=C.most_common(10)
    print(nm,'clauses',tot,'orbits',len(C),'top10 share',round(sum(v for k,v in top)/tot,3))
    for k,v in top[:10]: print('  ',v,k)
from metrics import cover_number
LS=[set(L) for L in lines]
cov=Counter(); p0line=0; tot=0
for c in cls:
    K=[abs(l)-1 for l in c]
    cn=cover_number(K,LS,pl); cov[cn]+=1
    if cn==1 and len(K)>=2:
        a,b=K[0],K[1]; l=(set(pl[a])&set(pl[b])).pop()
        if fpts['P'] in LS[l]: p0line+=1
    elif cn==1: 
        pass
print('cover-number distribution',sorted(cov.items()),'single-line clauses on a P0-line',p0line,'of',cov[1])
