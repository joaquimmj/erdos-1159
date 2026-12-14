import sys
from ortools.sat.python import cp_model
from ind import pgp, norm
p=13; pts,idx,L=pgp(p); N=p*p+p+1
S=[]
for line in open('../../../../results/q13_cap5.txt'):
    line=line.strip()
    if line and not line.startswith('#'): S.append(idx[norm(tuple(int(c) for c in line.split()[:3]),p)])
s=len(S); Ss=set(S); T=s-p-1; t=-(-T//3); r=-(-(s-1)//3)
pl=[[] for _ in range(N)]
for j,l in enumerate(L):
    for i in l: pl[i].append(j)
# my own type enumeration
types=[]
for t4 in range(N):
    for t3 in range(N):
        t2=None
        # sum k(k-1)t = s(s-1): 2t2+6t3+12t4
        rem=s*(s-1)-6*t3-12*t4
        if rem<0: break
        if rem%2: continue
        t2=rem//2; t1=N-t2-t3-t4
        if t1<0: continue
        if t1+2*t2+3*t3+4*t4==s*(p+1): types.append((t1,t2,t3,t4))
Emax=t*(p+1)+(7*p)//3
types=[a for a in types if a[1]+a[2]+a[3]<=Emax]
print('s',s,'T',T,'t',t,'r',r,'types',len(types),'Urange',min(a[1]+a[2]+a[3] for a in types),max(a[1]+a[2]+a[3] for a in types),'max t3',max(a[2] for a in types),flush=True)
mode=sys.argv[1]; secs=float(sys.argv[2])
m=cp_model.CpModel()
k=[m.NewBoolVar('') for _ in range(N)]; d=[m.NewBoolVar('') for _ in range(N)]
for j in range(N): m.Add(k[j]+d[j]<=1)
for Q in range(N):
    u=sum(k[j]+d[j] for j in pl[Q])
    m.Add(u<=p)
    if Q in Ss:
        m.Add(u>=r); m.Add(3*sum(k[j] for j in pl[Q])+sum(d[j] for j in pl[Q])>=s-1)
    else:
        m.Add(u>=t)
        if 'off' in mode: m.Add(3*sum(k[j] for j in pl[Q])+sum(d[j] for j in pl[Q])>=T)
x=[len(Ss.intersection(l)) for l in L]
if 'cap' in mode:   # K-points lie on <=4 of the s dual lines P* (visible incidence data, used by the 1/4 counting bound)
    for j in range(N):
        if x[j]>4: m.Add(k[j]==0)
for j in range(N):
    m.AddHint(k[j], 1 if x[j]>=3 else 0); m.AddHint(d[j], 1 if x[j]==2 else 0)
KK=m.NewIntVar(0,N,''); DD=m.NewIntVar(0,N,'')
m.Add(KK==sum(k)); m.Add(DD==sum(d))
m.AddAllowedAssignments([KK,DD],[(a[2]+a[3],a[1]) for a in types])
sv=cp_model.CpSolver(); sv.parameters.num_workers=1; sv.parameters.max_time_in_seconds=secs
st=sv.Solve(m); print(mode,sv.StatusName(st),flush=True)
if st in (cp_model.OPTIMAL,cp_model.FEASIBLE):
    K={j for j in range(N) if sv.Value(k[j])}; D={j for j in range(N) if sv.Value(d[j])}; U=K|D
    for Q in range(N):
        a=sum(j in K for j in pl[Q]); b=sum(j in D for j in pl[Q])
        assert a+b<=p
        if Q in Ss: assert a+b>=r and 3*a+b>=s-1
        else: assert a+b>=t
    off=min(3*sum(j in K for j in pl[Q])+sum(j in D for j in pl[Q]) for Q in range(N) if Q not in Ss)
    from collections import Counter
    print('|K|',len(K),'|D|',len(D),'min offS 3k+d',off,'vs T',T,'F-loads of K',sorted(Counter(x[j] for j in K).items()),'of D',sorted(Counter(x[j] for j in D).items()),flush=True)
