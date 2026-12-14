from ind import *
import json
W='../../2026-12-13_wave45_work_not_in_repo/'
D='../../../../notes/research/2026-12-13_wave45_q7_core_extraction/out/'
U=[(0,0,1),(0,1,1),(1,0,1)]
def parse(fn):
    out=set()
    for l in open(fn):
        if l.startswith('*') or not l.strip(): continue
        t=l.replace(';','').split(); rhs=int(t[-1]); terms=t[:-2]
        cs={int(terms[i]) for i in range(0,len(terms),2)}; vs=frozenset(int(terms[i+1][1:])-1 for i in range(0,len(terms),2))
        assert len(cs)==1; out.add((vs,cs.pop(),rhs))
    return out
def mine(R): 
    return {(frozenset(P),1 if s=='>=' else -1, r if s=='>=' else -r) for lab,P,s,r in R}
for name,sh,labf in (('q7_U2_full','U2',None),('q7_B0_mus','B0','mus_q7_B0_seed0.labels.json'),('q7_U3_full','U3',None)):
    pts,lines,R=rows(7,sh,U)
    if labf: labs=set(json.load(open(D+labf))); R=[r for r in R if r[0] in labs]
    a=parse(W+name+'.opb'); b=mine(R); print(name,len(a),len(b),'equal' if a==b else 'DIFF',len(a^b))
