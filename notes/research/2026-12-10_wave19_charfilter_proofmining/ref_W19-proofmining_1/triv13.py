import pickle,sys
sys.path.insert(0,'/home/user/erdos-1159/src')
from gen_cube import plane,norm
from collections import Counter
from trivial import line_implied
import canon
p=13; pts,idx,lines=plane(p); n=len(pts)
pl=[[] for _ in range(n)]
for j,L in enumerate(lines):
    for i in L: pl[i].append(j)
LS=[set(L) for L in lines]; canon.setup(lines)
cls,full,bare=pickle.load(open('q13.pkl','rb'))
lid=lambda u: idx[norm(u,p)]
P0,Q1,R=idx[(0,0,1)],idx[(1,0,0)],idx[norm((1,0,1),p)]
L0,L1,M1,L2=lid((1,0,0)),lid((0,1,0)),lid((0,0,1)),lid((1,p-1,0))
units={P0:True,Q1:True,R:True}
for i in lines[L0]:
    if i!=P0: units[i]=False
for i in lines[M1]:
    if i!=Q1: units[i]=False
for i in lines[L1]:
    if pts[i][0]==1 and pts[i][2] not in (0,1): units[i]=(pts[i][2]==4)
for i in lines[L2]:
    if pts[i][0]==1 and pts[i][2]!=0: units[i]=(pts[i][2] in (1,2,3))
pencil={0:4,1:4,4:4,5:4,6:4,7:4,8:4,9:4,10:4,11:4,12:4,2:1,3:1}
def allowed(l):
    if P0 in LS[l]:
        if l==L0: return (1,)
        # slope of line: a point (1,mu,z) on it
        for i in LS[l]:
            if pts[i][0]==1: return (pencil[pts[i][1]],)
    return (1,2,3,4)
A=[];B=[];C=[]
for c in cls:
    K=[abs(x)-1 for x in c]
    single = len(K)==1 or all(k in LS[(set(pl[K[0]])&set(pl[K[1]])).pop()] for k in K)
    if line_implied(c,LS,pl,allowed,units): A.append(c)
    elif single: B.append(c)
    else: C.append(c)
print('q13 1134: short',len(cls),' single-line implied',len(A),' single-line other (class/lex artefacts or genuine)',len(B),' multi-line',len(C))
fpts={'P':P0,'Q':Q1,'R':R}; flines={'L0':L0,'L1':L1,'M1':M1,'L2':L2}
def plabel(x):
    a,b,c=pts[x]
    if (a,b)==(0,0): return 'P'
    if a==0: return 'T'
    return {4:'F',1:'T'}[pencil[b*pow(a,-1,p)%p]]
fu=Counter(); ba=Counter()
for c in C:
    fu[canon.canon(list(c),lines,pl,fpts,flines,plabel)]+=1
    ba[canon.canon(list(c),lines,pl,{},{},None,frame=False)]+=1
for nm,X in (('frame-aware incidence types',fu),('frame-free incidence types',ba)):
    top=X.most_common(10); print(nm,'#',len(X),'top10 share',round(sum(v for _,v in top)/len(C),3))
Bp=Counter()
for c in B:
    K=[abs(x)-1 for x in c]; l=(set(pl[K[0]])&set(pl[K[1]])).pop() if len(K)>1 else None
    Bp['P0-line' if l is not None and P0 in LS[l] else 'other']+=1
print('single-line-other by line kind',dict(Bp))
pickle.dump((A,B,C),open('q13split.pkl','wb'))
