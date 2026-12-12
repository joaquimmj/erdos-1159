import sys, struct
sys.path.insert(0,'.')
from gf import PG
q=int(sys.argv[1]); G=PG(q); N=G.N
import numpy as np
J=np.full((N,N),65535,dtype=np.uint16)
for j,l in enumerate(G.L):
    for a in l:
        for b in l:
            if a!=b: J[a,b]=j
LP=np.array(G.L,dtype=np.uint16)
fr=[G.idx[(1,0,0)],G.idx[(0,1,0)],G.idx[(0,0,1)],G.idx[(1,1,1)]]
with open('inc_q%d.bin'%q,'wb') as f:
    f.write(struct.pack('iii',q,N,q+1)); f.write(struct.pack('4i',*fr)); f.write(J.tobytes()); f.write(LP.tobytes())
