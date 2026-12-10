import json,sys
from analyze import *
def ev(F,A,t,m):
    # evaluate poly array at (t,m) and partial derivatives
    q=F.q; val=0; dt=0; dmm=0
    for i,j in zip(*np.nonzero(A)):
        c=int(A[i,j]); tm=1
        for _ in range(i): tm=int(F.MUL[tm,t])
        mm=1
        for _ in range(j): mm=int(F.MUL[mm,m])
        val=int(F.ADD[val,F.MUL[c,F.MUL[tm,mm]]])
        if i>0:
            tm1=1
            for _ in range(i-1): tm1=int(F.MUL[tm1,t])
            dt=int(F.ADD[dt,F.MUL[F.INT[i%F.p,c],F.MUL[tm1,mm]]])
        if j>0:
            mm1=1
            for _ in range(j-1): mm1=int(F.MUL[mm1,m])
            dmm=int(F.ADD[dmm,F.MUL[F.INT[j%F.p,c],F.MUL[tm,mm1]]])
    return val,dt,dmm
def eigdata(F,S,pts,lines):
    ld=loads(S,lines)
    aff,vT,vm,d=setup(F,S,pts,lines,ld)
    # affine lines y = m x + T: count affine points of S on them (Q not on these lines)
    out=[]
    for t in range(F.q):
        for m in range(F.q):
            k=sum(1 for (a,b) in aff if int(F.ADD[F.ADD[t,F.MUL[a,m]],F.NEG[b]])==0)
            v1=ev(F,vT,t,m); v2=ev(F,vm,t,m)
            out.append((k,v1[0],v2[0],(v1[1],v1[2],v2[1],v2[2])))
    return out,d
if __name__=="__main__":
    q=int(sys.argv[1]); F=Field(q); pts,idx,lines=pg(F)
    rows=[json.loads(l) for l in open(sys.argv[2])]
    for r in rows[int(sys.argv[3]):int(sys.argv[4])]:
        out,d=eigdata(F,r['S'],pts,lines)
        C=Counter()
        for k,a,b,J in out:
            if k>=3:
                rad = J[1]==0 and J[2]==0 and J[0]==J[3]
                C[(k,'sing' if a==0 and b==0 else 'NS','rad' if rad else 'nonrad',J[0] if rad else J)]+=1
            elif k==2:
                # eigenvalues ratio: trace,det
                tr=int(F.ADD[J[0],J[3]]); det=int(F.ADD[F.MUL[J[0],J[3]],F.NEG[F.MUL[J[1],J[2]]]])
                C[(2,'tr',tr,'det',det)]+=1
            elif k<=1:
                if a==0 and b==0: C[(k,'SING!')]+=1
        print(r['s'],r['maxload'],r['pclosed'],sorted(C.items(),key=str))
