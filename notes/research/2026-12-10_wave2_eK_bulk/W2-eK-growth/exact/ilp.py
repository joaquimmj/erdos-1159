# exact e_K(PG(2,p)) by ILP (HiGHS): min #empty lines s.t. every line has <= K points of S.
# usage: ilp.py p K timelimit
import sys, highspy, numpy as np
sys.path.insert(0,'scratch/atk/W2-eK-growth')
from singer import singer
p,K,tl=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3])
N,D=singer(p)
h=highspy.Highs(); h.setOptionValue('output_flag',False); h.setOptionValue('time_limit',tl); h.setOptionValue('threads',1)
inf=highspy.kHighsInf
# vars: x_0..x_{N-1} points, e_0..e_{N-1} empty indicators
for i in range(N): h.addVar(0,1)
for j in range(N): h.addVar(0,1)
h.changeColsCost(N,np.arange(N,2*N,dtype=np.int32),np.ones(N))
h.changeColsIntegrality(2*N,np.arange(2*N,dtype=np.int32),np.array([highspy.HighsVarType.kInteger]*(2*N)))
h.changeObjectiveSense(highspy.ObjSense.kMinimize)
for j in range(N):
    L=[(d+j)%N for d in D]
    h.addRow(-inf,K,len(L),np.array(L,dtype=np.int32),np.ones(len(L)))
    idx=np.array(L+[N+j],dtype=np.int32)
    h.addRow(1,inf,len(idx),idx,np.ones(len(idx)))   # sum x + e_j >= 1
# symmetry breaking (light): point 0 in S is WLOG? only if S nonempty -> fine for K>=1 (optimal S nonempty)
h.changeColBounds(0,1,1)
h.run()
info=h.getInfo(); st=h.getModelStatus()
sol=h.getSolution().col_value
S=[i for i in range(N) if sol[i]>0.5]
loads=[sum(((d+j)%N) in set(S) for d in D) for j in range(N)]
assert max(loads)<=K
emp=sum(1 for l in loads if l==0)
print(f"p={p} K={K} status={h.modelStatusToString(st)} best={emp} bound={info.mip_dual_bound:.3f} size={len(S)} gap={info.mip_gap:.3f}")
print("S",*S)
