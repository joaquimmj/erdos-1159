import sys,json,random
from satcap import solve
p=int(sys.argv[1]); C=int(sys.argv[2]); base=json.load(open(sys.argv[3]))[0]; keep=int(sys.argv[4]); n=int(sys.argv[5]); maxs=int(sys.argv[6]); out=sys.argv[7]
from pysat.card import CardEnc,EncType
sols=[]
for t in range(n*3):
    s,P,Lines,N=solve(p,C)
    fix=random.sample(base,keep)
    e=CardEnc.atmost(list(range(1,N+1)),bound=maxs,top_id=10**6,encoding=EncType.seqcounter)
    for cl in e.clauses: s.add_clause(cl)
    for i in fix: s.add_clause([i+1])
    # forbid base itself
    s.add_clause([-(i+1) for i in base])
    if s.solve(): 
        m=s.get_model(); S=[i for i in range(N) if m[i]>0]
        if S not in sols: sols.append(S); print(len(S),flush=True)
    if len(sols)>=n: break
json.dump(sols,open(out,'w'))
