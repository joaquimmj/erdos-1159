import numpy as np,sys,re
for fn in sys.argv[1:]:
    p,K=map(int,re.search(r'p(\d+)_K(\d+)',fn).groups())
    def tri(i):
        if i<p*p: return (i//p,i%p,1)
        if i<p*p+p: return (i-p*p,1,0)
        return (1,0,0)
    S=[tri(int(x)) for x in open(fn).read().split()]
    P=np.array([(1,y,z) for y in range(p) for z in range(p)]+[(0,1,z) for z in range(p)]+[(0,0,1)])
    C=((P@np.array(S).T)%p==0).sum(1)
    print(fn.split('/')[-1],len(S),len(set(S)),'ext',int((C==0).sum()),'max',int(C.max()))
