import sys, time
from ortools.sat.python import cp_model
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def run(Q,C,k,mult,tl=60,workers=1,minsize=False,seed=0):
    D=list(map(int,open(f'D{Q}.txt').read().split())); N=Q*Q+Q+1
    p=list(factor(Q))[0]
    step=N//k
    # multipliers: powers of mult (mult is integer multiplier like p^j), group generated
    mults={1}
    if mult>1:
        m=mult%N
        while m not in mults: mults.add(m); m=m*mult%N
    orb=[-1]*N; reps=[]
    for x in range(N):
        if orb[x]>=0: continue
        st=[x]; orb[x]=len(reps)
        while st:
            y=st.pop()
            for z in [(y+step)%N]+[(y*m)%N for m in mults]:
                if orb[z]<0: orb[z]=len(reps); st.append(z)
        reps.append(x)
    no=len(reps)
    lines=[]; seen=set()
    for i in range(N):
        L=tuple(sorted(orb[(d+i)%N] for d in D))
        if L in seen: continue
        seen.add(L); lines.append(L)
    m=cp_model.CpModel(); X=[m.NewBoolVar(f'x{j}') for j in range(no)]
    from collections import Counter
    for L in lines:
        c=Counter(L)
        e=sum(v*X[o] for o,v in c.items())
        m.Add(e>=1); m.Add(e<=C)
    sz=[0]*no
    for x in range(N): sz[orb[x]]+=1
    if minsize: m.Minimize(sum(sz[j]*X[j] for j in range(no)))
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=workers; s.parameters.random_seed=seed
    t=time.time(); r=s.Solve(m)
    st=s.StatusName(r)
    S=None
    if r in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        S=sorted(x for x in range(N) if s.Value(X[orb[x]]))
    return st,no,len(lines),S,time.time()-t
if __name__=='__main__':
    Q,C,k,mult,tl=map(int,sys.argv[1:6])
    st,no,nl,S,t=run(Q,C,k,mult,tl)
    print(Q,C,k,mult,st,'orbits',no,'lineorbs',nl,'size',len(S) if S else None,'t=%.1f'%t,flush=True)
    if S: open(f'wit_Q{Q}_C{C}_k{k}_m{mult}.txt','w').write(' '.join(map(str,S)))
