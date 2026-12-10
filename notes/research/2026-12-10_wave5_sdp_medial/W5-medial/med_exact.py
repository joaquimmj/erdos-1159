# exact mediality / associativity statistics for a point set R in PG(2,p)
import sys, itertools
import numpy as np
def load(fn):
    f=open(fn).read().split('\n'); p=int(f[0].split()[0].split('=')[1])
    return p,[tuple(map(int,l.split())) for l in f[1:] if l.strip()]
def cross(a,b,p): return ((a[1]*b[2]-a[2]*b[1])%p,(a[2]*b[0]-a[0]*b[2])%p,(a[0]*b[1]-a[1]*b[0])%p)
def norm(v,p):
    for i in range(3):
        if v[i]%p:
            inv=pow(v[i],p-2,p); return tuple((x*inv)%p for x in v)
def optable(p,R):
    n=len(R); L={}
    for i in range(n):
        for j in range(i+1,n):
            L.setdefault(norm(cross(R[i],R[j],p),p),set()).update((i,j))
    op=-np.ones((n,n),dtype=np.int64)
    loads={}
    for l,s in L.items():
        loads[len(s)]=loads.get(len(s),0)+1
        if len(s)==3:
            a,b,c=sorted(s); 
            for x,y,z in itertools.permutations((a,b,c)): op[x,y]=z
    return op,loads
def mediality(op):
    n=op.shape[0]; tot=med=0
    # proper grids: x,y,z,w with 9 distinct points, rows {x,y,a},{z,w,b},{c,d,e}; cols {x,z,c},{y,w,d},{a,b,e}
    for x in range(n):
      for y in range(n):
        a=op[x,y]
        if a<0: continue
        for z in range(n):
          c=op[x,z]
          if c<0 or z in (y,a): continue
          for w in range(n):
            b=op[z,w]; d=op[y,w]
            if b<0 or d<0: continue
            if len({x,y,z,w,a,b,c,d})<8: continue
            e1=op[a,b]; e2=op[c,d]
            if e1<0 or e2<0: continue
            tot+=1; med+= (e1==e2)
    return med,tot
def assoc(op,e):
    n=op.shape[0]
    def pl(x,y):
        if x==y: return -1
        t=op[x,y]; 
        if t<0: return -1
        if t==e: return -1
        return op[e,t]
    ok=tot=0
    for x in range(n):
      for y in range(n):
        s=pl(x,y)
        if s<0: continue
        for z in range(n):
          t=pl(y,z)
          if t<0: continue
          l=pl(s,z); r=pl(x,t)
          if l<0 or r<0: continue
          tot+=1; ok+=(l==r)
    return ok,tot
if __name__=='__main__':
    for fn in sys.argv[1:]:
        p,R=load(fn); op,loads=optable(p,R); n=len(R)
        md,t=mediality(op)
        D=loads.get(2,0)+6*loads.get(4,0)
        best=max(assoc(op,e)[0]/max(1,assoc(op,e)[1]) for e in range(0,n,max(1,n//4)))
        print(f"{fn} p={p} m={n} D={D} loads={dict(sorted(loads.items()))} medial={md}/{t}={md/max(t,1):.3f} 1/m={1/n:.3f} assoc(best e of 4)={best:.3f}",flush=True)
