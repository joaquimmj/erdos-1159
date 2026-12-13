import sys, json, numpy as np
sys.path.insert(0,'.'); from rv import tau
sys.path.insert(0,'../../2026-12-12_wave28_p3_char0/scripts'); import common as W28
g=W28.PG(8); N=len(g.P); inc=np.zeros((N,N),dtype=np.int8)
for j,L in enumerate(g.L): inc[j,L]=1
I=inc.astype(np.int64); G=I@I.T; assert (G[~np.eye(N,dtype=bool)]==1).all() and (np.diag(G)==9).all()
S=json.load(open('../../2026-12-10_wave19_charfilter_proofmining/W19-charfilter/sets_q8.json'))[0]
x=np.zeros(N,dtype=np.int64); x[S]=1; ld=I@x; print(len(S),ld.min(),ld.max())
D=list(np.where((ld==2)|(ld==3))[0]); t=tau(inc,D,3,300); print('f',len(D),'tau3',t,'sigma3',len(D)+t[0]-31.5)
t0=tau(inc,[],3,300); print('m3(8) ILP',t0)
