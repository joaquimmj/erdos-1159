import json,sys
from analyze import *
def iterate(F,vT,vm,d,n):
    D=n*max(d-1,0)+d+3
    def ap(X): return F.add(pmul(F,vT,dT(F,X),D),pmul(F,vm,dm(F,X),D))
    a=np.zeros((D,D),dtype=np.int64); a[1,0]=1
    b=np.zeros((D,D),dtype=np.int64); b[0,1]=1
    for _ in range(n): a=ap(a); b=ap(b)
    w=F.sub(pmul(F,vT,b,D),pmul(F,vm,a,D))
    return not w.any()
q=int(sys.argv[1]); F=Field(q); pts,idx,lines=pg(F)
seen=set()
for l in open(sys.argv[2]):
    r=json.loads(l); key=str(r['spec'])
    if key in seen and len(sys.argv)<4: continue
    seen.add(key)
    aff,vT,vm,d=setup(F,r['S'],pts,lines)
    print(r['s'],key,'p-closed',r['pclosed'],'q-closed',iterate(F,vT,vm,d,q),'p^2:',iterate(F,vT,vm,d,F.p**2) if F.p**2!=q else '')
