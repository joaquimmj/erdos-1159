import sys,time,math
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver
from ag import ag_lines
def window(q,C):
    # integer s allowed by sum_i (i-1)(C-i) t_i >= 0 : s^2-(Cq+C+1)s+C(q^2+q)<=0 ; plus Jamison s>=2q-1
    out=[s for s in range(q*q+1) if s*s-(C*q+C+1)*s+C*(q*q+q)<=0 and s>=2*q-1]
    return out
def build(q,C,M=None,sym=True,enc=EncType.seqcounter,card=True):
    L=ag_lines(q); n=q*q; cnf=CNF(); top=n
    for l in L:
        lits=[x+1 for x in l]; cnf.append(lits)
        e=CardEnc.atmost(lits,bound=C,top_id=top,encoding=enc); top=max(top,e.nv); cnf.extend(e.clauses)
    if sym:
        # line y=0 : points x*q+0 ; contains (0,0),(1,0); (0,1) in S
        cnf.append([0*q+0+1]); cnf.append([1*q+0+1]); cnf.append([0*q+1+1])
        if M is not None:
            lits=[x*q+1 for x in range(q)]
            e=CardEnc.equals(lits,bound=M,top_id=top,encoding=enc); top=max(top,e.nv); cnf.extend(e.clauses)
    if card:
        W=window(q,C)
        if not W: return None,L
        lits=list(range(1,n+1))
        e=CardEnc.atleast(lits,bound=W[0],top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
        e=CardEnc.atmost(lits,bound=W[-1],top_id=top,encoding=EncType.seqcounter); top=max(top,e.nv); cnf.extend(e.clauses)
    return cnf,L
if __name__=="__main__":
    q=int(sys.argv[1]); C=int(sys.argv[2]); solver=sys.argv[3] if len(sys.argv)>3 else 'cadical195'
    proof=len(sys.argv)>4
    cnf,L=build(q,C,M=C)
    if cnf is None: print('window empty'); sys.exit()
    t=time.time()
    s=Solver(name=solver,bootstrap_with=cnf.clauses,with_proof=proof)
    r=s.solve(); 
    print('AG',q,'cap',C,'SAT' if r else 'UNSAT',solver,round(time.time()-t,1),'s',flush=True)
    if r:
        S=[v-1 for v in s.get_model() if 0<v<=q*q]; print('S=',S,len(S))
        loads=[len(set(S)&set(l)) for l in L]; print('loads',min(loads),max(loads))
    elif proof:
        cnf.to_file(f'ag{q}_c{C}.cnf'); open(f'ag{q}_c{C}.drat','w').write('\n'.join(s.get_proof()))
