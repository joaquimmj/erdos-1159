import sys; sys.path.insert(0,'.')
from rlp import *
def norm(v,q):
    v=[x%q for x in v]; k=next(x for x in v if x); inv=pow(k,-1,q); return tuple(x*inv%q for x in v)
def check_set(q, S, name):
    pts, lines = plane(q); N=len(pts); Sset=set(S); s=len(Sset)
    load=[len(Sset.intersection(L)) for L in lines]
    assert min(load)>=1 and max(load)<=4, (min(load),max(load))
    t=tuple(load.count(i) for i in range(1,5))
    through=[[] for _ in range(N)]
    for li,L in enumerate(lines):
        for P in L: through[P].append(li)
    prof={}
    for P in range(N):
        a=tuple(sum(1 for li in through[P] if load[li]==i) for i in range(1,5))
        k=('S' if P in Sset else 'O', a); prof[k]=prof.get(k,0)+1
    assert t in tvecs(q,s)
    res=[]
    for pairs in (False,True):
        lab,R,B,cols=build(q,s,t if pairs else None,pairs)
        assert all(k in cols for k in prof), [k for k in prof if k not in cols]
        z=[Fr(prof.get(c,0)) if c[0]!='t' else Fr(t[c[1]]) for c in cols]
        bad=[l for l,r,b in zip(lab,R,B) if sum(ri*zi for ri,zi in zip(r,z))!=b]
        res.append(bad)
    print(name,'q',q,'s',s,'t',t,'nprof',len(prof),'violated base',res[0],'violated LP2',res[1])
    return prof
if __name__=='__main__':
    for f,q in (('q7_cap4.txt',7),('q11_cap4.txt',11)):
        pts,_=plane(q); idx={p:i for i,p in enumerate(pts)}
        S=[idx[norm([int(x) for x in l.split()[:3]],q)] for l in open('/home/user/erdos-1159/results/'+f) if l.strip() and not l.startswith('#')]
        pr=check_set(q,S,f)
        if q==11: print(pr)
