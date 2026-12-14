# Independent NS-degree checker (reviewer): cyclic Singer model from a perfect difference set,
# dual feasibility via random row compression + Gaussian elimination mod r.
import sys, itertools, random, time
import numpy as np
DS = {3:[0,1,3,9], 4:[3,6,7,12,14], 5:[1,5,11,24,25,27]}
def plane(q):
    N=q*q+q+1; D=DS[q]
    diffs={(a-b)%N for a in D for b in D if a!=b}; assert len(diffs)==N-1
    lines=[frozenset((d+i)%N for d in D) for i in range(N)]
    return N,lines
def canon(S,N):
    return min(tuple(sorted((x-s)%N for x in S)) for s in S) if S else ()
def run(q,C,D,r,seed=1):
    N,lines=plane(q)
    ptlines=[[i for i,L in enumerate(lines) if p in L] for p in range(N)]
    def good(S):
        cnt={}
        for p in S:
            for i in ptlines[p]:
                cnt[i]=cnt.get(i,0)+1
                if cnt[i]>C: return False
        return True
    # orbit reps of good sets up to size D
    levels=[{()}]
    for s in range(1,D+1):
        nxt=set()
        for S in levels[-1]:
            for p in range(N):
                if p in S: continue
                T=S+(p,)
                if good(T): nxt.add(canon(T,N))
        levels.append(nxt)
    col={}
    for lv in levels:
        for S in lv: col[S]=len(col)
    ncol=len(col)
    rows=[]
    for s in range(0,D-C+1):
        for U in levels[s]:
            Us=set(U)
            for L in lines:
                row={}
                for j in range(C+1):
                    for J in itertools.combinations(sorted(L),j):
                        W=Us|set(J)
                        if len(W)>D or not good(W): continue
                        c=col[canon(tuple(W),N)]
                        row[c]=(row.get(c,0)+(-1)**j)%r
                row={k:v for k,v in row.items() if v}
                if row: rows.append(row)
    m=ncol+40
    rng=np.random.default_rng(seed)
    RM=np.zeros((m,ncol),dtype=np.int64)
    for row in rows:
        coef=rng.integers(0,r,size=m,dtype=np.int64)
        ks=np.fromiter(row.keys(),dtype=np.int64); vs=np.fromiter(row.values(),dtype=np.int64)
        RM[:,ks]=(RM[:,ks]+np.outer(coef,vs)%r)%r
    def rank(A):
        A=A.copy()%r; rk=0; nr,nc=A.shape
        for c in range(nc):
            piv=None
            nzs=np.nonzero(A[rk:,c])[0]
            if len(nzs)==0: continue
            p=rk+nzs[0]
            A[[rk,p]]=A[[p,rk]]
            inv=pow(int(A[rk,c]),r-2,r)
            A[rk]=(A[rk]*inv)%r
            nz=np.nonzero(A[:,c])[0]; nz=nz[nz!=rk]
            if len(nz): A[nz]=(A[nz]-np.outer(A[nz,c],A[rk]))%r
            rk+=1
            if rk==nr: break
        return rk
    e=np.zeros((1,ncol),dtype=np.int64); e[0,col[()]]=1
    r1=rank(RM); r2=rank(np.vstack([RM,e]))
    return dict(q=q,C=C,D=D,r=r,cols=ncol,rows=len(rows),rank=r1,dual=(r2>r1))
if __name__=='__main__':
    q,C,Dlo,Dhi=map(int,sys.argv[1:5]); rs=list(map(int,sys.argv[5].split(',')))
    for r in rs:
        for D in range(Dlo,Dhi+1):
            t=time.time(); res=run(q,C,D,r); res['t']=round(time.time()-t,1); print(res,flush=True)
            if not res['dual']: break
