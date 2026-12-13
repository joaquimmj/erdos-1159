import itertools, math, sys
from math import gcd, sqrt, comb
PERMS=list(itertools.permutations(range(3)))
def Phi(j,tau,e): return sum(comb(j,i)*e**((i-2)/2)*tau**i for i in range(2,j+1))
def run(r, brute=False):
    q=3**r; n=q-1; divs=[d for d in range(1,n+1) if n%d==0]
    found=0; minval=None; mintau=None; rows=[]
    for tp in range(2, n//4+1):
        for sp_ in range(1,tp):
            if gcd(sp_,tp)!=1 or (sp_*tp*(tp-sp_))%3==0: continue
            for P in PERMS:
                tr=(sp_,tp,0); a=[tr[P[0]],tr[P[1]],tr[P[2]]]
                X=(a[0]-a[2])%n; Y=(a[1]-a[2])%n
                d=(Y-3*X)%n
                for e in divs:
                    if 4*e*tp>=n: break      # need C=4 < n/(e t')
                    ed=(e*d)%n
                    if ed!=0 and ed!=n//2: continue   # K=H'^(e) in Stab
                    g=gcd(d,n); c=g+(g if (n//2)%g==0 else 0)
                    if c>=n: tau=0.0
                    else: tau=sqrt(n/c-1)
                    if brute:
                        # brute-force tau: count S0 points per H'-orbit
                        S0=[(x,(3*x)%n) for x in range(n)]+[(x,(3*x+n//2)%n) for x in range(n)]
                        S0s=set(S0); orbit={}
                        cnts=[]
                        seen=set()
                        for P0 in S0:
                            if P0 in seen: continue
                            orb=[((P0[0]+k*X)%n,(P0[1]+k*Y)%n) for k in range(n)]
                            cc=sum(1 for z in orb if z in S0s); seen|=set(z for z in orb if z in S0s)
                            cnts.append(cc)
                        tb=sum(sqrt((cc/n)*(1-cc/n)) for cc in cnts)/2
                        assert abs(tb-tau)<1e-9,(tb,tau,cnts,c)
                    val=tp**4*min(e**3,1+Phi(4,tau,e))
                    found+=1
                    rows.append((val,tp,sp_,e,tau,P))
    rows.sort()
    print(f"q={q}: reps of cyclic K<=Stab with tame (s',t') and C=4<n/(et'): {found}")
    for row in rows[:5]: print("   val=t'^4*min(e^3,1+Phi4)=%.1f t'=%d s'=%d e=%d tau=%.3f perm=%s"%row, " kappa*sqrt(q)=%.4f"%(1.2e-3*sqrt(q)))
    if rows: print("   min tau among these:",min(r_[4] for r_ in rows))
for r in map(int,sys.argv[1:]): run(r, brute=(r<=5))
