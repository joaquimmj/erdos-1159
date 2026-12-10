import sys, numpy as np, highspy, json, time
sys.path.insert(0,'/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/scripts')
from pg import incidence
p=int(sys.argv[1]); C=int(sys.argv[2]); T=float(sys.argv[3])
L=incidence(p); N=p*p+p+1
h=highspy.Highs(); h.setOptionValue('output_flag',False); h.setOptionValue('time_limit',T); h.setOptionValue('threads',1)
inf=highspy.kHighsInf
for i in range(N): h.addVar(0,1)
h.changeColsIntegrality(N,np.arange(N,dtype=np.int32),np.array([highspy.HighsVarType.kInteger]*N))
h.changeColsCost(N,np.arange(N,dtype=np.int32),np.ones(N))
for l in range(N):
    idx=np.array(L[l],dtype=np.int32); h.addRow(1,C,len(idx),idx,np.ones(len(idx)))
# symmetry-light: fix point 0 in set (some point is) 
t=time.time(); h.run()
info=h.getInfo(); st=h.modelStatusToString(h.getModelStatus())
print(json.dumps(dict(p=p,C=C,status=st,best=info.objective_function_value,bound=info.mip_dual_bound,time=round(time.time()-t,1),ratio_best=info.objective_function_value/p,ratio_bound=info.mip_dual_bound/p)))
sol=h.getSolution().col_value
pts=[i for i in range(N) if sol[i]>0.5]
json.dump(dict(p=p,cap=C,points=pts),open(f'min_p{p}_C{C}.json','w'))
