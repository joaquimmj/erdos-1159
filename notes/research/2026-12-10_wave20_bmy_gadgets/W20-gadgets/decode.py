from real import *
import sys
B=[(0, 1, 5), (0, 1, 3), (1, 2, 1), (1, 5, 1), (1, 3, 4), (1, 4, 5), (1, 0, 2), (1, 2, 2), (1, 2, 6), (1, 2, 0), (1, 6, 0)]
p=7
n,L,col=matroid(B,p)
fr,P,vars=param(n,L,col)
print('frame',fr); print(P)
gens=[]
for v in L:
    for c in v[2:]: gens.append(det3(P[v[0]],P[v[1]],P[c]))
nonc=[t for t in itertools.combinations(range(n),3) if t not in col]
for char in [0]:
  for skip in range(len(nonc)):
    s=f'LIB "elim.lib";\nring r=({char}),({",".join(vars)}),dp;\noption(redSB);\n'
    s+="ideal I="+(",".join(gens))+";\nI=std(I);\n"
    s+="list D=list("+",".join(det3(*[P[i] for i in t]) for j,t in enumerate(nonc) if j!=skip)+");\n"
    s+="int k; for(k=1;k<=size(D);k++){ I=std(sat(I,D[k])); if(deg(I[1])==0){print(\"UNIT\");quit;} }\n"
    s+="print(\"OK\");print(dim(I));print(I);quit;\n"
    out=run(s)
    if 'UNIT' not in out: print(nonc[skip],out)
