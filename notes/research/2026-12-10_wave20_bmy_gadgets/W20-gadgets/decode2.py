from real import *
B=[(0, 1, 5), (0, 1, 3), (1, 2, 1), (1, 5, 1), (1, 3, 4), (1, 4, 5), (1, 0, 2), (1, 2, 2), (1, 2, 6), (1, 2, 0), (1, 6, 0)]
p=7
n,L,col=matroid(B,p)
fr,P,vars=param(n,L,col)
gens=[]
for v in L:
    for c in v[2:]: gens.append(det3(P[v[0]],P[v[1]],P[c]))
nonc=[t for t in itertools.combinations(range(n),3) if t not in col]
import sys
char=sys.argv[1]
s=f'LIB "primdec.lib";\nring r=({char}),({",".join(vars)}),dp;\noption(redSB);\n'
s+="ideal I="+(",".join(gens))+";\n"
s+="list D=list("+",".join(det3(*[P[i] for i in t]) for t in nonc)+");\n"
s+="list M=minAssGTZ(I); int i,k; for(i=1;i<=size(M);i++){ ideal J=std(M[i]); string z=\"\"; int cnt=0; for(k=1;k<=size(D);k++){ if(reduce(D[k],J)==0){z=z+string(k)+\" \";cnt++;} } print(\"COMP \"+string(i)+\" dim \"+string(dim(J))+\" nzero \"+string(cnt)); print(z); if(cnt<=6){print(J);} }\nquit;\n"
out=run(s,600)
names=nonc
for line in out.split('\n'):
    if line.strip() and all(c.isdigit() or c==' ' for c in line.strip()):
        print('  vanish:',[names[int(k)-1] for k in line.split()])
    else: print(line)
