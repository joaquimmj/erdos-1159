# Independent two-stage reproduction of the W42 p=13 centre witness, then test the off-S weighted demand 3|Q*∩K|+|Q*∩D| >= T
import sys
from ortools.sat.python import cp_model
from ind import pgp, norm
from collections import Counter
p=13; pts,idx,L=pgp(p); N=p*p+p+1
S=[]
for line in open('../../../../results/q13_cap5.txt'):
    line=line.strip()
    if line and not line.startswith('#'): S.append(idx[norm(tuple(int(c) for c in line.split()[:3]),p)])
s=len(S); Ss=set(S); T=s-p-1; t=-(-T//3); r=-(-(s-1)//3)
pl=[[] for _ in range(N)]
for j,l in enumerate(L):
    for i in l: pl[i].append(j)
x=[len(Ss.intersection(l)) for l in L]
size=int(sys.argv[1]); secs1=float(sys.argv[2]); secs2=float(sys.argv[3]); seed=int(sys.argv[4]) if len(sys.argv)>4 else 0
# type with t2+t3+t4=size
ty=None
for t4 in range(N):
    for t3 in range(N):
        rem=s*(s-1)-6*t3-12*t4
        if rem<0: break
        if rem%2: continue
        t2=rem//2; t1=N-t2-t3-t4
        if t1>=0 and t1+2*t2+3*t3+4*t4==s*(p+1) and t2+t3+t4==size: ty=(t1,t2,t3,t4)
print('type',ty,flush=True)
m=cp_model.CpModel(); u=[m.NewBoolVar('') for _ in range(N)]
for Q in range(N):
    c=sum(u[j] for j in pl[Q]); m.Add(c<=p); m.Add(c>=(r if Q in Ss else t))
m.Add(sum(u)==size)
sv=cp_model.CpSolver(); sv.parameters.num_workers=1; sv.parameters.max_time_in_seconds=secs1; sv.parameters.random_seed=seed
st=sv.Solve(m); print('stage1',sv.StatusName(st),flush=True)
if st not in (cp_model.OPTIMAL,cp_model.FEASIBLE): sys.exit()
U=[j for j in range(N) if sv.Value(u[j])]
for off in ((True,) if len(sys.argv)>5 else (False,True)):
    m=cp_model.CpModel(); k={j:m.NewBoolVar('') for j in U}
    for Q in range(N):
        Lu=[j for j in pl[Q] if j in k]
        if Q in Ss: m.Add(3*sum(k[j] for j in Lu)+sum(1-k[j] for j in Lu)>=s-1)
        elif off: m.Add(3*sum(k[j] for j in Lu)+sum(1-k[j] for j in Lu)>=T)
    m.Add(sum(k.values())==ty[2]+ty[3])
    sv=cp_model.CpSolver(); sv.parameters.num_workers=1; sv.parameters.max_time_in_seconds=secs2
    st=sv.Solve(m); print('stage2 off=%s'%off,sv.StatusName(st),flush=True)
    if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
        K={j for j in U if sv.Value(k[j])}; D=set(U)-K
        for P in S: assert 3*sum(j in K for j in pl[P])+sum(j in D for j in pl[P])>=s-1
        w=[3*sum(j in K for j in pl[Q])+sum(j in D for j in pl[Q]) for Q in range(N) if Q not in Ss]
        print(' |K|',len(K),'|D|',len(D),'offS weighted min',min(w),'#offS Q with weight<T',sum(1 for v in w if v<T),'of',len(w),
              'K F-loads',sorted(Counter(x[j] for j in K).items()),'D F-loads',sorted(Counter(x[j] for j in D).items()),flush=True)
