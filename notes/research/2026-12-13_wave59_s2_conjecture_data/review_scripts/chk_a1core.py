# Independent recount of Prop A1 / Ball-row exclusions (no reuse of repo code).
from fractions import Fraction as Fr
from sympy import primerange
import re
def spectra(p,s):
    N=p*p+p+1
    X=s*(s-1)-2*s*(p+1)+2*N
    if X%2: return []
    Q=X//2; c=s*(p+1)-N-2*Q   # t3=Q-3t4, t2=3t4+c
    lo=max(0,-(-(-c)//3)); hi=Q//3
    out=[]
    for t4 in range(lo,hi+1):
        t3=Q-3*t4; t2=3*t4+c; t1=N-t4-t2-t3
        if min(t1,t2,t3)>=0:
            assert t1+2*t2+3*t3+4*t4==s*(p+1) and 2*t2+6*t3+12*t4==s*(s-1)
            out.append((t1,t2,t3,t4))
    return out
def ballB(t,p): return min(Fr(2*t+1,2)*(p+1),(t+1)*p)
def alive(p,s,sp,useball):
    T=s-p-1; t=-(-T//3); res=[]
    for (t1,t2,t3,t4) in sp:
        D=t2+t3
        if (s-(1-p))%3==0 and 2*D<3*(p+1): continue   # W1-A05 Thm 2 case A
        if useball and 2<=t<p and t2+t3+t4 < ballB(t,p): continue
        res.append((t1,t2,t3,t4))
    return res
tot_new=0; tot_new397=0; pr397=set(); lowside_new=0; firstkills={}
viol=0
for p in primerange(13,1010):
    for s in range(p+2, 3*p+3):
        sp=spectra(p,s)
        if not sp: continue
        a0=alive(p,s,sp,False); a1=alive(p,s,sp,True)
        if a0 and not a1:
            if s>=2*p+1:
                tot_new+=1
                if p<=397: tot_new397+=1; pr397.add(p)
                firstkills.setdefault(p,[]).append(s)
            else: lowside_new+=1
        # closed form necessary condition on survivors
        if a1:
            u=2*s-4*p-5; T=s-p-1; t=-(-T//3); r=3*t-T
            if 2<=t<=(p-1)//2 and not (u*u <= (22-4*r)*p+3-4*r): viol+=1
print('new kills s>=2p+1:',tot_new,' p<=397:',tot_new397,'over',len(pr397),'primes; kills at s<=2p (vs W1-A05 only):',lowside_new,'closed-form violations',viol)
for p in (13,23,397,1009): print(p,firstkills.get(p), [2*s-4*p-5 for s in firstkills.get(p,[])])
# open spectra p=17,19
for p in (17,19):
    N=p*p+p+1
    txt=open(f'../../../../results/counting/final_status_p{p}.txt').read()
    for k,s,ts in re.findall(r'k=(\d+) s=(\d+): open, t4 in \[([\d, ]+)\]',txt):
        s=int(s); ts=[int(v) for v in ts.split(',')]
        sp={x[3]:x for x in spectra(p,s)}
        T=s-p-1;t=-(-T//3); B=ballB(t,p)
        rem=[t4 for t4 in ts if sum(sp[t4][1:])<B]
        if rem: print('p',p,'case',k,s,'removed',rem,'2p+1=',2*p+1)
