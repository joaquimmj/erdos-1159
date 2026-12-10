exec(open('honest.py').read())
def dot(u,w): 
    r=0
    for x,y in zip(u,w): r=A[r][M[x][y]]
    return r
onl=[[vi for vi,vv in enumerate(verts) if P in G.L[vv[2]]] for P in S]
bad=sum(1 for li,P in enumerate(S) for vi in onl[li] if dot(G.P[P],verts[vi][0])!=0); print("dot check failures",bad)
L0=[li for li,P in enumerate(S) if p0 in onl[li] and norm(G.P[P])==t]; print("L0 index",L0)
# conic-line incidence counts as points over F27: conic C meets line L0 in how many F27 points?
li=L0[0]; P=S[li]
lineptsX=[i for i,X in enumerate(pts) if dot(G.P[P],X)==0]
print("F27 points of conic0 on L0:",len(set(lineptsX)&onC[0]))
import numpy as np
k=np.array([vv[1] for vv in verts])
def Gval(a,c,b,honest,b1=None,b2=None):
    nv=len(verts); N=26; n=len(S)
    Cp=np.zeros(nv)
    for o in conics: Cp[o]+=1
    blown=[i for i in range(nv) if k[i]>=3 or Cp[i]>0]; Bset=set(blown)
    comps=[]  # (g, w)
    # index: lines 0..n-1, conics n..n+N-1, E_p next, then E1,E2 if honest (E_p0 is replaced by E1)
    Eidx={}
    for i in range(n): comps.append(a)
    for j in range(N): comps.append(c)
    for p in blown: Eidx[p]=len(comps); comps.append(b[p] if not (honest and p==p0) else b1)
    if honest: E2=len(comps); comps.append(b2)
    m=len(comps); I=np.zeros((m,m))
    linesets=[set(o) for o in onl]; csets=[set(o) for o in conics]
    for x in range(n):
        I[x,x]=1-len(linesets[x]&Bset)
        for y in range(x+1,n):
            com=linesets[x]&linesets[y]; I[x,y]=I[y,x]=0 if com&Bset else 1
        for j in range(N):
            I[x,n+j]=I[n+j,x]=2-len(linesets[x]&csets[j])
    for j in range(N):
        I[n+j,n+j]=4-len(csets[j])
        for l in range(j+1,N): I[n+j,n+l]=I[n+l,n+j]=4-len(csets[j]&csets[l])
    for p in blown:
        e=Eidx[p]; I[e,e]=-1
        for x in range(n):
            if p in linesets[x]: I[e,x]=I[x,e]=1
        for j in range(N):
            if p in csets[j]: I[e,n+j]=I[n+j,e]=1
    KY2=9-len(blown); eY=3+len(blown)
    if honest:
        L=L0[0]; e1=Eidx[p0]
        KY2-=1; eY+=1
        I[e1,e1]=-2; I[e1,L]=I[L,e1]=0
        for j in range(N): I[e1,n+j]=I[n+j,e1]=0
        I[E2,E2]=-1; I[E2,e1]=I[e1,E2]=1; I[E2,L]=I[L,E2]=1
        for j in range(N): I[E2,n+j]=I[n+j,E2]=1
        I[L,L]-=1
        for j in range(N):
            I[n+j,n+j]-=1; I[L,n+j]-=1; I[n+j,L]-=1
            for l in range(j+1,N): I[n+j,n+l]-=1; I[n+l,n+j]-=1
    assert (I-np.diag(np.diag(I))>=0).all(), "negative intersection"
    w=np.array(comps); g=np.zeros(m)
    KC=2*g-2-np.diag(I)
    KD2=KY2+2*(w*KC).sum()+w@I@w
    nodes=I-np.diag(np.diag(I)); nodes_on=nodes.sum(1)
    eorb=eY-(w*(2-2*g-nodes_on)).sum()-0.5*(nodes*(w[:,None]+w[None,:]-np.outer(w,w))).sum()
    return 3*eorb-KD2
a,c=0.905,0.22
Cp=np.zeros(len(verts))
for o in conics: Cp[o]+=c
W=a*k+Cp; b=np.clip(2-W/2,0,1)
print("formal model G",Gval(a,c,b,False))
best=None
for b1 in np.linspace(0,1,21):
  for b2 in np.linspace(0,1,21):
    g_=Gval(a,c,b,True,b1,b2)
    if best is None or g_<best[0]: best=(g_,b1,b2)
print("honest (tangent at p0, 2nd-order contact) min over b1,b2:",best)
