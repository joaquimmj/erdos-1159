import itertools,json,sys
from real import det3,param,run
def script(n,L,char):
    col=set()
    for v in L:
        for t in itertools.combinations(sorted(v),3): col.add(t)
    L=[sorted(v) for v in L]
    fr,P,vars=param(n,L,col)
    gens=[det3(P[v[0]],P[v[1]],P[c]) for v in L for c in v[2:]]
    nonc=[t for t in itertools.combinations(range(n),3) if t not in col]
    s=f'LIB "elim.lib";\nring r=({char}),({",".join(vars)}),dp;\n'
    s+="ideal I="+(",".join(gens))+";\nI=std(I);\n"
    s+="list D=list("+",".join(det3(*[P[i] for i in t]) for t in nonc)+");\n"
    s+="int k; for(k=1;k<=size(D);k++){ I=std(sat(I,D[k])); if(deg(I[1])==0){print(\"UNIT\");quit;} }\nprint(\"OK\");quit;\n"
    return s
for l in open(sys.argv[1]):
    if l.startswith('{'):
        d=json.loads(l); n=d['min']
        for ch in [0,3]:
            out=run(script(n,d['lines'],ch),300)
            print(n,'char',ch,'UNIT(non-realizable)' if 'UNIT' in out else ('realizable' if 'OK' in out else out[:100]))
