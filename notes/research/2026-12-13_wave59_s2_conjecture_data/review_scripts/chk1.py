from ind import *
names=['cap_q11_C4','cap_q11_C5','cap_q13_C5','cap_q17_C5','cap_q19_C5','cap_q23_C6','cap_q29_C6','cap_q31_C6','cap_q37_C6','baer_q9','q9_unital','cap_q9_C4','baer_q25','cap_q27_C4','cap_q27_C6']
cache={}
for n in names:
    q,S=loadset(n)
    if q not in cache: cache[q]=plane(q)
    F,pts,lines=cache[q]
    ind=np.zeros(len(pts),bool); ind[S]=True
    ld=[int(ind[L].sum()) for L in lines]
    print(n,q,len(S),min(ld),max(ld),'N=',len(pts),'nlines',len(lines),'ptsPerLine',set(len(L) for L in lines))
# two conics x^2=yz and x^2=yz+z^2 (u=1)
for q in [5,7,9,11,13,17,19,23,25,27,29,31,37]:
    F,pts,lines=plane(q); P=np.array(pts)
    x2=F.M[P[:,0],P[:,0]]; yz=F.M[P[:,1],P[:,2]]; z2=F.M[P[:,2],P[:,2]]
    A=set(np.where(x2==yz)[0]); B=set(np.where(x2==F.A[yz,z2])[0])
    U=np.zeros(len(pts),bool); U[list(A|B)]=True
    mx=max(int(U[L].sum()) for L in lines); lo=2*q+2.5-math.sqrt(6*q+2.25)
    print('q',q,'|A|',len(A),'|B|',len(B),'|A&B|',len(A&B),'k',int(U.sum()),'maxload',mx,'win4lo %.1f'%lo)
