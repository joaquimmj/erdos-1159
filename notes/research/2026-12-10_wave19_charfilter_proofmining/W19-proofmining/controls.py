import itertools,sys,json,time
from geom import pg,incidence
from pysat.solvers import Cadical195
from pysat.card import CardEnc,EncType
def unital9():
    F,pts,lines,idx=pg(9)
    def pw(a,e):
        r=1
        for _ in range(e): r=F.mul[r][a]
        return r
    S=[i for i,p in enumerate(pts) if F.add[F.add[pw(p[0],4)][pw(p[1],4)]][pw(p[2],4)]==0]
    return S
def satcap(q,cap=4,tl=None,smax=None,orbits=None):
    F,pts,lines,idx=pg(q); n=len(pts)
    cl=[]
    from pysat.card import CardEnc
    top=n
    for L in lines:
        cl.append([i+1 for i in L])
        e=CardEnc.atmost([i+1 for i in L],bound=cap,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cl+=e.clauses
    if smax:
        e=CardEnc.atmost(list(range(1,n+1)),bound=smax,top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cl+=e.clauses
    if orbits:
        for O in orbits:
            for a,b in zip(O,O[1:]): cl+=[[-(a+1),b+1],[a+1,-(b+1)]]
    S=Cadical195(bootstrap_with=cl)
    r=S.solve()
    if not r: return None
    m=S.get_model(); return [i for i in range(n) if m[i]>0]
def check(q,S,cap=4):
    F,pts,lines,idx=pg(q); s=set(S)
    c=[len(s&set(L)) for L in lines]
    return min(c),max(c)
if __name__=='__main__':
    U=unital9(); print('unital9',len(U),check(9,U))
    t=time.time(); S8=satcap(8); print('q8',len(S8),check(8,S8),time.time()-t)
    json.dump({'9':U,'8':S8},open('controls.json','w'))
