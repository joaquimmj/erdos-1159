import sys, json, numpy as np
sys.path.insert(0,'/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/scripts')
import pg
for f in ['best_p11','best_p31','best_p37']:
    d=json.load(open(f'/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/data/best_sets/{f}.json'))
    p=d['p']; q=p; Lines=pg.incidence(p); N=len(Lines)
    A=np.zeros((N,N),int); A[np.repeat(np.arange(N),p+1),Lines.ravel()]=1
    x=np.zeros(N); x[d['points']]=1; s=int(x.sum())
    L=A@x; mu=s*(q+1)/N
    pen=A.T@L
    T3=np.allclose(pen, s+q*x)
    T1=np.isclose(((L-mu)**2).sum(), q*s*(N-s)/N)
    print(f,p,"s",s,"cap",int(L.max()),"min",int(L.min()),"T1",T1,"T3",T3)
