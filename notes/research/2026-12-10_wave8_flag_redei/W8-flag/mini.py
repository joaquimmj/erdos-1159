import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import coo_matrix
class Sys:
    def __init__(s): s.v=[]; s.ix={}; s.rows=[]
    def var(s,name):
        if name not in s.ix: s.ix[name]=len(s.v); s.v.append(name)
        return name
    def eq(s,row,rhs,tag=None):
        s.rows.append(({k:c for k,c in row.items() if c},rhs,tag))
    def solve(s,obj=None,integer=True,tl=60):
        n,m=len(s.v),len(s.rows); r=[];c=[];d=[];b=np.zeros(m)
        for k,(row,rhs,_) in enumerate(s.rows):
            for x,co in row.items(): r.append(k);c.append(s.ix[x]);d.append(co)
            b[k]=rhs
        A=coo_matrix((d,(r,c)),shape=(m,n)).tocsr()
        cc=np.zeros(n)
        for x,w in (obj or {}).items(): cc[s.ix[x]]=w
        res=milp(cc,constraints=LinearConstraint(A,b,b),bounds=Bounds(0,np.inf),integrality=np.ones(n) if integer else np.zeros(n),options=dict(time_limit=tl))
        if res.x is None: return res.status,None
        return res.status,{s.v[k]:int(round(res.x[k])) if integer else res.x[k] for k in range(n)}
    def check(s,sol):
        return [tag for row,rhs,tag in s.rows if sum(c*sol.get(x,0) for x,c in row.items())!=rhs]
