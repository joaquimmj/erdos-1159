# numerically solve the char-0 ideal (zero-dim) and check whether solutions give genuine realisations
import sys,json,subprocess,itertools,re
sys.dont_write_bytecode=True
import mpmath as mp
mp.mp.dps=60
from gensing import gen
FR=[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
def cr(a,b): return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def nrm(v):
    m=max(abs(x) for x in v); return tuple(x/m for x in v)
def det(a,b,c): return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def evalconf(fr,st,tv):
    V={}
    for x,v in zip(fr,FR): V[x]=tuple(mp.mpc(c) for c in v)
    pi=0
    for s in st:
        if s[0]=='C':
            _,x,(a,b),(c,d)=s; V[x]=nrm(cr(nrm(cr(V[a],V[b])),nrm(cr(V[c],V[d]))))
        else:
            _,x,a,b=s; t=tv[pi]; pi+=1; V[x]=nrm(tuple(V[a][i]+t*V[b][i] for i in range(3)))
    return V
def check(n,lines,fr,st,npar,singfile):
    txt=open(singfile).read().split('ring rz=')[0]
    vars_=['t%d'%i for i in range(1,max(npar,1)+1)]
    txt+='\nLIB "solve.lib"; ideal GQ=std(I); def R=solve(GQ,60,"nodisplay"); setring R; int i; for(i=1;i<=size(SOL);i++){print("SOL"); print(SOL[i]);} quit;'
    open('num.sing','w').write(txt)
    out=subprocess.run(['timeout','600','Singular','-q','num.sing'],capture_output=True,text=True).stdout
    sols=[]
    for blk in out.split('SOL')[1:]:
        vals=[x.strip().rstrip(',') for x in blk.strip().split('\n') if x.strip() and not x.strip().startswith('[')]
        sols.append(vals)
    coll=set()
    for L in lines:
        for t in itertools.combinations(L,3): coll.add(t)
    res=[]
    for vals in sols:
        tv=[]
        for v in vals[:npar]:
            v=v.replace('I','j').replace('i','j')
            tv.append(mp.mpc(complex(eval(v))) if 'j' in v else mp.mpf(v))
        V=evalconf(fr,st,tv)
        mincoll_max=0; noncoll_min=mp.mpf(10)
        for t in itertools.combinations(range(n),3):
            d=abs(det(V[t[0]],V[t[1]],V[t[2]]))
            if t in coll: mincoll_max=max(mincoll_max,d)
            else: noncoll_min=min(noncoll_min,d)
        res.append(dict(t=[str(mp.nstr(x,12)) for x in tv],max_coll_det=float(mincoll_max),min_noncoll_det=float(noncoll_min)))
    return res,out[:300]
