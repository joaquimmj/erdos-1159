import sys, highspy, numpy as np, time
from plane import pg2
def solve(p,C,lo,hi,tl=120,obj=None):
    pts,idx,lines=pg2(p); n=len(pts)
    h=highspy.Highs(); h.setOptionValue("output_flag",False); h.setOptionValue("time_limit",float(tl))
    h.setOptionValue("threads",1)
    for i in range(n): h.addVar(lo,hi)
    for i in range(n): h.changeColIntegrality(i,highspy.HighsVarType.kInteger)
    if obj=='min':
        for i in range(n): h.changeColCost(i,1.0)
    for l in lines:
        h.addRow(1,C,len(l),np.array(l,dtype=np.int32),np.ones(len(l)))
    t=time.time(); h.run(); st=h.modelStatusToString(h.getModelStatus())
    g=None
    if st=='Optimal':
        g=[round(x) for x in h.getSolution().col_value]
    return st,g,time.time()-t
if __name__=="__main__":
    mode=sys.argv[1]; p=int(sys.argv[2]); C=int(sys.argv[3]); tl=float(sys.argv[4]) if len(sys.argv)>4 else 120
    if mode=='signed': lo,hi=-3,3
    elif mode=='multi': lo,hi=0,C
    else: lo,hi=0,1
    st,g,t=solve(p,C,lo,hi,tl)
    print(mode,p,C,st,round(t,1), None if g is None else (sum(g), sorted(set(g)), {v:g.count(v) for v in set(g)}))
