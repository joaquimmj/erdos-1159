import sys,time,json
from fol import *
def ptid(F,idx,v): return idx[normalize_pt(F,[x%F.q for x in v])]
def projtri(p,F,idx):
    sq={(x*x)%p for x in range(1,p)}
    S={ptid(F,idx,v) for v in [(1,0,0),(0,1,0),(0,0,1)]}
    for s in sq: S|={ptid(F,idx,(0,1,-s)),ptid(F,idx,(1,-s,0)),ptid(F,idx,(-s,0,1))}
    return sorted(S)
def megyesi(p,t,F,idx):
    g=next(g for g in range(2,p) if all(pow(g,(p-1)//r,p)!=1 for r in range(2,p) if (p-1)%r==0 and all(r%k for k in range(2,r))))
    G={pow(g,t*k,p) for k in range((p-1)//t)}
    S={ptid(F,idx,(x,0,1)) for x in G}|{ptid(F,idx,(0,y,1)) for y in range(p) if y not in G}
    pts=[(x,0) for x in G]+[(0,y) for y in range(p) if y not in G]
    dirs=set()
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            (a,b),(c,e)=pts[i],pts[j]
            dirs.add(ptid(F,idx,(c-a,e-b,0)))
    return sorted(S|dirs)
if __name__=="__main__":
    for p in map(int,sys.argv[1:]):
        F=Field(p); pts,idx,lines=pg(F)
        fams=[('projtri',projtri(p,F,idx))]
        for t in (3,4,5,6):
            if (p-1)%t==0: fams.append((f'megyesi{t}',megyesi(p,t,F,idx)))
        for name,S in fams:
            ld=loads(S,lines); assert min(ld)>=1
            ptl_ok=all(any(ld[li]==1 for li,L in enumerate(lines) if i in L) for i in S)
            t0=time.time()
            aff,vT,vm,d=setup(F,S,pts,lines,ld)
            if d>=p: print(p,name,len(S),'d>=p skip'); continue
            a,b,w=pcurv(F,vT,vm,d)
            print(p,name,'s',len(S),'d',d,'cap',max(ld),'minimal',ptl_ok,'pclosed',not w.any(),'%.1fs'%(time.time()-t0),flush=True)
