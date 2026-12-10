import json,sys
from collections import Counter
def pg(p):
    pts=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]
    lines=[frozenset(i for i,P in enumerate(pts) if sum(x*y for x,y in zip(L,P))%p==0) for L in pts]
    return pts,lines
def analyze(p,S):
    pts,lines=pg(p);N=len(pts);S=set(S);s=len(S)
    li=[len(L&S) for L in lines]
    t=Counter(li); assert min(li)>=1 and max(li)<=4, (min(li),max(li))
    on=[[] for _ in pts]
    for j,L in enumerate(lines):
        for x in L: on[x].append(j)
    prof=[tuple(sum(1 for j in on[x] if li[j]==i) for i in (1,2,3,4)) for x in range(N)]
    bad=0
    for x in range(N):
        a=prof[x]
        if sum(a)!=p+1: bad+=1
        w=a[1]+2*a[2]+3*a[3]
        if w!=(s-1 if x in S else s-p-1): bad+=1
    for i in range(4):
        for j in range(4):
            lhs=sum(prof[x][i]*prof[x][j] for x in range(N))
            if lhs!=t[i+1]*t[j+1]+(p*t[i+1] if i==j else 0): bad+=1
    # Jamison layer
    minimal=all(prof[x][0]>=1 for x in S)
    jam_pt=all(prof[x][0]>=2*p+1-s for x in S)
    jam_line=all(sum(prof[x][0] for x in L&S)>=2*p-1-s+li[j] for j,L in enumerate(lines))
    D=t[2]+t[3]; Dform=-(s*s-(4*p+5)*s+4*N)//2
    return dict(s=s,t=dict(sorted(t.items())),D=D,Dform=Dform,bad=bad,minimal=minimal,jam_pt=jam_pt,jam_line=jam_line,
                Sprof=Counter(prof[x] for x in S),Oprof=len(Counter(prof[x] for x in range(N) if x not in S)))
if __name__=='__main__':
    d=json.load(open(sys.argv[1])); print(analyze(d['p'],d['points']))
