import numpy as np, itertools, sys, math
from fractions import Fraction
q=int(sys.argv[1]); which=sys.argv[2]
assert all(q%p for p in range(2,q)) # prime only
# points of PG(2,q)
pts=[]
for x in range(q):
    for y in range(q): pts.append((x,y,1))
for x in range(q): pts.append((x,1,0))
pts.append((1,0,0))
N=len(pts); idx={p:i for i,p in enumerate(pts)}
def norm(v):
    v=[c%q for c in v]
    for c in reversed(v):
        if c: inv=pow(c,q-2,q); return tuple((a*inv)%q for a in v)
lines=[]
for l in pts:
    lines.append([i for i,p in enumerate(pts) if sum(a*b for a,b in zip(l,p))%q==0])
inc=np.zeros((N,N),bool)
for j,L in enumerate(lines): inc[L,j]=True
Lab=-np.ones((N,N),int)
for j,L in enumerate(lines):
    for a in L:
        for b in L:
            if a!=b: Lab[a,b]=j
Nn=q*q+q+1; D=24*q+9
s=((4*q+5)+(1 if which=='+' else -1)*math.sqrt(D))/2
K=s*(s-1)/N
y={'0':1.0,'1':s/N,'2':K/(N-1),'3c':2*K/((q+1)*q*(q-1)),'3t':K*(s-4)/(q**3*(q+1)),
 '4c':2*K/((q+1)*q*(q-1)*(q-2)),'31':2*K*(s-4)/((q+1)*q**3*(q-1)),'4q':K*(s-4)*(s-9)/(q**3*(q+1)*(q-1)**2)}
# sanity: totals equal C(s,k)
from math import comb
tri_c=N*comb(q+1,3); tri_t=comb(N,3)-tri_c
q4c=N*comb(q+1,4); q31=N*comb(q+1,3)*q*q; q4q=comb(N,4)-q4c-q31
print('s',s,'sum1',N*y['1'],'sum2',comb(N,2)*y['2'],s*(s-1)/2)
print('sum3',tri_c*y['3c']+tri_t*y['3t'],s*(s-1)*(s-2)/6)
print('sum4',q4c*y['4c']+q31*y['31']+q4q*y['4q'],s*(s-1)*(s-2)*(s-3)/24)
def typ(S):
    S=sorted(set(S)); k=len(S)
    if k<=2: return str(k)
    if k==3: return '3c' if Lab[S[0],S[1]]==Lab[S[0],S[2]] else '3t'
    if k==4:
        cols=[Lab[a,b]==Lab[a,c] for a,b,c in itertools.combinations(S,3)]
        n=sum(cols)
        return '4c' if n==4 else ('31' if n==1 else '4q')
    raise
# linear constraints: SA on all B types, |B|<=4: P(S∩B=T)=sum_{T<=U<=B}(-1)^{|U-T|} y_U
reps={'1':[0],'2':None}
L0=lines[0]
a,b,c,d=L0[:4]; e=[i for i in range(N) if not inc[i,0]][0]
f=[i for i in range(N) if i!=e and not inc[i,0] and Lab[e,i]!=Lab[e,a] and Lab[e,i]!=Lab[e,b] and Lab[e,i]!=Lab[e,c]][0]
Bs={'2':[a,b],'3c':[a,b,c],'3t':[a,b,e],'4c':[a,b,c,d],'31':[a,b,c,e],'4q':[a,b,e,f]}
for nm,B in Bs.items():
    assert typ(B)==nm,(nm,typ(B))
    mn=1e9
    for r in range(len(B)+1):
        for T in itertools.combinations(B,r):
            rest=[x for x in B if x not in T]; v=0
            for r2 in range(len(rest)+1):
                for U in itertools.combinations(rest,r2):
                    v+=(-1)**r2*y[typ(list(T)+list(U)) if T or U else '0']
            mn=min(mn,v)
    print('SA',nm,'min',mn)
# line-local: P(S∩L=A), |A|=k: sum_{j} (-1)^j C(q+1-k,j) y_{k+j collinear}
yc=[1,y['1'],y['2'],y['3c'],y['4c']]
for k in range(0,5):
    v=sum((-1)**j*comb(q+1-k,j)*yc[k+j] for j in range(0,5-k))
    print('lineloc',k,v)
# moment matrix
pairs=list(itertools.combinations(range(N),2))
P=np.array(pairs); M_=1+N+len(pairs)
M=np.zeros((M_,M_))
M[0,0]=1; M[0,1:N+1]=y['1']; M[1:N+1,0]=y['1']
for i in range(N):
    for j in range(N):
        M[1+i,1+j]=y['1'] if i==j else y['2']
pv=np.array([y[typ(p)] for p in pairs])
M[0,N+1:]=pv; M[N+1:,0]=pv
for i in range(N):
    for t,(a_,b_) in enumerate(pairs):
        v=y[typ([i,a_,b_])]
        M[1+i,N+1+t]=v; M[N+1+t,1+i]=v
# pair-pair, vectorized via type code
a1=P[:,0][:,None]; b1=P[:,1][:,None]; c1=P[:,0][None,:]; d1=P[:,1][None,:]
nP=len(pairs); blk=2000
for st in range(0,nP,blk):
    A=a1[st:st+blk];B=b1[st:st+blk]
    for r in range(A.shape[0]):
        aa=A[r,0];bb=B[r,0]
        cc=P[:,0];dd=P[:,1]
        out=np.empty(nP)
        sh_a=(cc==aa)|(dd==aa); sh_b=(cc==bb)|(dd==bb)
        nshare=sh_a.astype(int)+sh_b
        l=Lab[aa,bb]
        # size2
        out[nshare==2]=y['2']
        m1=nshare==1
        other=np.where(sh_a|sh_b, np.where((cc==aa)|(cc==bb),dd,cc),-1)
        col=Lab[aa,np.maximum(other,0)]==l  # wait other may equal aa
        col=(Lab[aa,np.maximum(other,0)]==l)|(Lab[bb,np.maximum(other,0)]==l)
        out[m1]=np.where(col[m1],y['3c'],y['3t'])
        m0=nshare==0
        cl=(Lab[aa,cc]==l)|(Lab[bb,cc]==l); dl=(Lab[aa,dd]==l)|(Lab[bb,dd]==l)
        lcd=Lab[cc,dd]
        a_on=Lab[aa,cc]==lcd; b_on=Lab[bb,cc]==lcd
        ncol=cl.astype(int)+dl  # c,d on line ab
        ncol2=a_on.astype(int)+b_on  # a,b on line cd
        t4c=(ncol==2)
        t31=(~t4c)&((ncol==1)|(ncol2==1))
        out[m0]=np.where(t4c[m0],y['4c'],np.where(t31[m0],y['31'],y['4q']))
        M[N+1+st+r,N+1:]=out
assert np.allclose(M,M.T)
if M_<10000:
    ev=np.linalg.eigvalsh(M); print('min eig',ev[0],'max',ev[-1])
    u=np.unique(np.round(ev,9)); print('distinct',u[:10],len(u))
else:
    import scipy.sparse.linalg as sl
    w=sl.eigsh(M,k=4,which='SA',return_eigenvectors=False,tol=1e-10); print('smallest eigs',sorted(w))
lam2=(s*(s-1)/N)*(q-3)*(q-4)/((q-1)*(q-2)*q*(q+1))
lam1=K*(q-3)*((3*q+2)*(q+2)-s*(q+1))/(q**4*(q*q-1))
print('lam1',lam1,'lam2',lam2)
