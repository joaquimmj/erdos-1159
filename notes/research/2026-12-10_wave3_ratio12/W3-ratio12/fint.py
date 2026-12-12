# minimal-degree polynomial first integrals (affine chart, l_{Q0} at infinity)
import sys,json
from core import *
def first_int(G,K,p,Dg):
    v1={k:(-c)%p for k,c in K.items()}; v2=G
    d=max(i+j for (i,j) in list(v1)+list(v2))
    mons=[(i,j) for i in range(Dg+1) for j in range(Dg+1-i) if not (i%p==0 and j%p==0)]
    outm=[(i,j) for i in range(Dg+d+1) for j in range(Dg+d+1-i)]
    oi={m:k for k,m in enumerate(outm)}
    M=flint.nmod_mat(len(outm),len(mons),p)
    for c,(i,j) in enumerate(mons):
        if i:
            for (a,b),kc in v1.items(): r=oi[(i-1+a,j+b)]; M[r,c]=(int(M[r,c])+i*kc)%p
        if j:
            for (a,b),gc in v2.items(): r=oi[(i+a,j-1+b)]; M[r,c]=(int(M[r,c])+j*gc)%p
    # nullspace
    X,nul=M.nullspace()
    sols=[]
    for k in range(nul):
        sols.append({mons[r]:int(X[r,k]) for r in range(len(mons)) if int(X[r,k])})
    return sols
if __name__=="__main__":
    p=int(sys.argv[1]);P,Lines=build(p); S=json.load(open(sys.argv[2]))[int(sys.argv[3])]
    aff=affine(S,p,P,Lines); G,K=redei(aff,p); d=len(S)-p-1
    for Dg in range(1,int(sys.argv[4])+1):
        fi=first_int(G,K,p,Dg)
        if fi:
            print('s',len(S),'d',d,'min poly first integral degree',Dg,'dim',len(fi)); 
            f=fi[0]; print(f if len(f)<40 else len(f))
            break
