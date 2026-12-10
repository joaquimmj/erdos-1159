import sys,glob,itertools,collections,csv
import numpy as np
W='scratch/atk/W16-cap5data/'
def norm(v,p):
    v=[x%p for x in v]
    for x in v:
        if x:
            i=pow(x,-1,p); return tuple(y*i%p for y in v)
cache={}
def plane(p):
    if p in cache: return cache[p]
    pts=sorted({norm(v,p) for v in itertools.product(range(p),repeat=3) if any(v)})
    A=np.array(pts); inc=((A@A.T)%p==0)
    cache[p]=(pts,{q:i for i,q in enumerate(pts)},inc); return cache[p]
rows=[]
for f in sorted(glob.glob(W+'wit/*.txt')):
    p=int(f.split('PG2_')[1].split('_')[0])
    pts,idx,inc=plane(p)
    S=[norm(list(map(int,l.split())),p) for l in open(f) if l.strip() and not l.startswith('#')]
    assert len(set(S))==len(S)
    v=np.zeros(len(pts),bool); v[[idx[x] for x in S]]=True
    x=inc[:,v].sum(1)
    s=len(S); q=p; N=q*q+q+1
    ok = x.min()>=1 and x.max()<=5 and (x==5).any()
    t=[int((x==i).sum()) for i in range(1,6)]
    I1 = 4*t[4]-2*(t[1]+t[2]) == s*s-(4*q+5)*s+4*N
    I2 = 4*t[0]-2*(t[2]+t[3]) == s*s-(6*q+7)*s+10*N
    E=3*t[1]+4*t[2]+3*t[3]; Ef=-s*s+s+5*s*(q+1)-5*N
    I=inc.astype(np.int32)
    prof=np.stack([I[x==i].sum(0) for i in range(1,6)],1)
    sig=(tuple(t),tuple(sorted(map(tuple,prof[v]))),tuple(sorted(map(tuple,prof[~v]))))
    c5=I[x==5].sum(0)
    # pencil exponent mass on 5-secants for off points: sum over L through Q of (x-1), fraction from 5-secants
    ex=(x-1)
    fr=[]
    for Qi in np.nonzero(~v)[0]:
        Ls=inc[:,Qi]; tot=ex[Ls].sum(); fr.append(ex[Ls & (x==5)].sum()/tot)
    t1bound=(s*s-(6*q+7)*s+10*N)/4
    rows.append(dict(f=f.split('/')[-1],p=p,s=s,ok=ok,t=t,I1=I1,I2=I2,Eok=E==Ef,sig=sig,maxa5=int(c5[v].max()),maxconc=int(c5.max()),cover=bool((c5>0).all()),fr=float(np.mean(fr)),t1r=t[0]/t1bound if t1bound>0 else None))
import pickle; pickle.dump(rows,open('rows.pkl','wb'))
print('n',len(rows),'ok',sum(r['ok'] for r in rows),'I1',sum(r['I1'] for r in rows),'I2',sum(r['I2'] for r in rows),'E',sum(r['Eok'] for r in rows))
cls=collections.defaultdict(set)
for r in rows: cls[r['p']].add(r['sig'])
print({p:len(c) for p,c in sorted(cls.items())}, sum(len(c) for c in cls.values()))
print('files per p',sorted(collections.Counter(r['p'] for r in rows).items()))
