import re,sys
from math import comb,factorial
def multi(n,parts):
    r=factorial(n)
    for x in parts: r//=factorial(x)
    return r
def cases(p):
    fn={17:'final_status_p17.txt',19:'final_status_p19.txt'}[p]
    out=[]
    for l in open('/home/user/erdos-1159/results/counting/'+fn):
        m=re.match(r'k=(\d+) s=(\d+): open',l)
        if m: out.append((int(m.group(1)),int(m.group(2))))
    return out
def nt(p):  # anharmonic orbit reps on {2..p-1}
    seen=set();r=0
    for t in range(2,p):
        if t in seen: continue
        inv=lambda x:pow(x,-1,p)
        orb={t,inv(t),(1-t)%p,inv((1-t)%p),t*inv((t-1)%p)%p,(t-1)*inv(t)%p}
        seen|=orb; r+=1
    return r
for p in (13,17,19):
    tot=0; NT=nt(p); NZ=comb(p-1,3)
    cs=cases(p) if p!=13 else [(7,27),(7,28),(8,28),(8,29),(8,30),(8,31),(9,31),(9,32),(10,33)]
    print('p',p,'t-reps',NT,'Z',NZ,'cases',len(cs))
    for k,s in cs:
        n=0; nbb=0
        for v3 in range(p+2):
            for v2 in range(p+2):
                v1=p+1-k-v2-v3
                if v2+2*v3!=s-1-3*k or v1<1: continue
                est=multi(p-2,[k-2,v1-1,v2,v3])/(v1*k*(k-1))
                n+=est
                if v1>=2*p+1-s: nbb+=est
        items=n*NT*NZ; tot+=items
        print(f'  {k}-{s}: pencils~{n:.0f} (BB86 v1>=2p+1-s: {nbb:.0f}) items~{items:,.0f}')
    print(' total items ~',f'{tot:,.0f}')
