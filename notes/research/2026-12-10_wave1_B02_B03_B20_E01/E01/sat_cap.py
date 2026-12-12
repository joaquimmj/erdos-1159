import sys,time
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
from geom import pg, aff_lines
def solve(npts,lines,C,tl=None):
    cnf=CNF(); top=npts
    for l in lines:
        lits=[x+1 for x in l]
        cnf.append(lits)
        enc=CardEnc.atmost(lits,bound=C,top_id=top,encoding=EncType.seqcounter)
        top=max(top,enc.nv); cnf.extend(enc.clauses)
    s=Cadical153(bootstrap_with=cnf.clauses)
    r=s.solve(); m=s.get_model() if r else None
    return r, ([v-1 for v in m if 0<v<=npts] if m else None)
if __name__=="__main__":
    for p in map(int,sys.argv[1:]):
        N,_,L=pg(p); n,A=aff_lines(p)
        for name,(np_,ls) in [('PG',(N,L)),('AG',(n,A))]:
            for C in range(2,8):
                t=time.time(); r,_=solve(np_,ls,C)
                print(name,p,C,r,round(time.time()-t,1),flush=True)
                if r: break
