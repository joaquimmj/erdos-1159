# cap-5 witnesses (s<=2p): identity, smoothness of Gamma, structure of E
from base import *
import glob,re,random
random.seed(7)
W='/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/'
def norm(v,p):
    v=[x%p for x in v]
    for i in (2,1,0):
        if v[i]:
            inv=pow(v[i],p-2,p); return tuple(x*inv%p for x in v)
def readw(f,p,P):
    idx={v:i for i,v in enumerate(P)}
    S=[]
    for line in open(f):
        if line.startswith('#') or not line.strip(): continue
        v=norm([int(x) for x in line.split()],p); S.append(idx[v])
    return S
files=sorted(glob.glob(W+'*.txt'))
bykey={}
for f in files:
    m=re.search(r'PG2_(\d+)_cap5_s(\d+)_',f); p,s=int(m.group(1)),int(m.group(2))
    if s<=2*p-1: bykey.setdefault(p,[]).append(f)
out=[]
for p in sorted(bykey):
    if p>31: continue
    P,L=inc(p)
    fl=bykey[p]; random.shuffle(fl)
    for f in fl[:6]:
        S=readw(f,p,P); ld=loads(p,S); s=len(S)
        tang=[i for i in range(len(L)) if ld[i]==1]; random.shuffle(tang)
        for li in tang[:2]:
            aff,ctx,R,G,H=setup(p,S,li,P,L)
            d=G.total_degree()
            D=G.discriminant('T'); Du=univ(p,D,ctx)
            drop=d*(d-1)-Du.degree()
            c0,fac=Du.factor()
            rat=sum(e for f_,e in fac if f_.degree()==1)
            nrf=sorted((f_.degree(),e) for f_,e in fac if f_.degree()>1)
            Edeg=sum(a*b for a,b in nrf); Esqf=all(e==1 for a,e in nrf)
            t,cnt=secstats(p,aff)
            N=sum(t[k] for k in t if k>=2); Rr=sum((k-2)*t[k] for k in t if k>=2)
            eps=rat-Rr
            GT=G.derivative('T'); GM=G.derivative('M')
            ratsing=sum(1 for (m,c),x in cnt.items() if x>=2 and int(GM(c,m))==0 and int(GT(c,m))==0)
            sq=[ (a,e) for a,e in nrf if e>1]
            print(p,s,d,'t5',t[5],'drop',drop,'eps',eps,'degE',Edeg,'slack',N-d*(p+1-d),'Esqf',Esqf,'ratsing',ratsing,'sqparts',sq,'maxdeg',max([a for a,e in nrf]+[0]),flush=True)
