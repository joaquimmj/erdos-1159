import sys, highspy, numpy as np, time
def plane(p):
    pts=[(1,a,b) for a in range(p) for b in range(p)]+[(0,1,b) for b in range(p)]+[(0,0,1)]
    N=len(pts)
    lines=[[i for i,P in enumerate(pts) if (P[0]*L[0]+P[1]*L[1]+P[2]*L[2])%p==0] for L in pts]
    return pts,lines
p=int(sys.argv[1]); C=int(sys.argv[2]); tl=float(sys.argv[3])
pts,lines=plane(p); N=len(pts)
h=highspy.Highs(); h.setOptionValue("output_flag",False); h.setOptionValue("time_limit",tl); h.setOptionValue("threads",1)
inf=highspy.kHighsInf
# vars: x_0..x_{N-1}, y_0..y_{N-1}
for i in range(N): h.addVar(0,1)
for j in range(N): h.addVar(0,1)
h.changeColsIntegrality(2*N, np.arange(2*N,dtype=np.int32), np.array([highspy.HighsVarType.kInteger]*(2*N)))
h.changeColsCost(2*N, np.arange(2*N,dtype=np.int32), np.array([0.0]*N+[1.0]*N))
for j,L in enumerate(lines):
    idx=np.array(L+[N+j],dtype=np.int32); h.addRow(1,inf,len(idx),idx,np.ones(len(idx)))
    idx=np.array(L,dtype=np.int32); h.addRow(-inf,C,len(idx),idx,np.ones(len(idx)))
# symmetry break: fix a point in S (wlog S nonempty)
h.changeColBounds(0,1,1)
t=time.time(); h.run()
info=h.getInfo()
print(p,C,"obj",info.objective_function_value,"bound",info.mip_dual_bound,"status",h.modelStatusToString(h.getModelStatus()),"t=%.1f"%(time.time()-t))
