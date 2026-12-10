import glob,re,random,time
from chk import *
random.seed(3)
W='/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-cap5data/wit/'
def norm(v,p):
    v=[x%p for x in v]
    for i in (2,1,0):
        if v[i]:
            inv=pow(v[i],p-2,p); return tuple(x*inv%p for x in v)
by={}
for f in glob.glob(W+'*.txt'):
    m=re.search(r'PG2_(\d+)_cap5_s(\d+)_',f)
    if m and int(m.group(2))<=2*int(m.group(1))-1: by.setdefault(int(m.group(1)),[]).append(f)
print({k:len(v) for k,v in by.items()})
t0=time.time()
for p in (11,13):
    P=points(p); L=lines_of(p,P); idx={v:i for i,v in enumerate(P)}
    fl=sorted(by.get(p,[])); random.shuffle(fl)
    for f in fl[:4]:
        S=[idx[norm([int(x) for x in l.split()],p)] for l in open(f) if l.strip() and not l.startswith('#')]
        Ss=set(S); ld=[len(Ss.intersection(l)) for l in L]
        tang=[i for i in range(len(L)) if ld[i]==1]; random.shuffle(tang)
        for li in tang[:2]:
            P0=[j for j in L[li] if j in Ss][0]
            r=analyse(p,coords(p,P,S,P[li],P0))
            print(p,r['s'],r['d'],'Dinf',r['Dinf'],'eps',r['eps'],'Edeg',r['Edeg'],'slack',r['slack'],r['ident'],'rs',r['ratsing'],r['loc_ok'],r['topsq']==(r['Dinf']==0),round(time.time()-t0),flush=True)
