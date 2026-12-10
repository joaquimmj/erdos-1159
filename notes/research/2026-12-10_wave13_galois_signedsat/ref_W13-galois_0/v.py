def pts(p):
    P=[(a,b,1) for a in range(p) for b in range(p)]+[(a,1,0) for a in range(p)]+[(1,0,0)]; return P
for f,p in [("results/q11_cap4.txt",11),("results/q13_cap5.txt",13)]:
    S=[tuple(map(int,l.split())) for l in open("/home/user/erdos-1159/"+f) if l.strip() and not l.startswith('#')]
    L=pts(p); cnt=[sum(1 for s in S if (s[0]*l[0]+s[1]*l[1]+s[2]*l[2])%p==0) for l in L]
    print(f,len(S),2*p,min(cnt),max(cnt))
