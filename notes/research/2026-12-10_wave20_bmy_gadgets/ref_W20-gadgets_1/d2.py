import itertools,subprocess,sys
B=[(0, 1, 5), (0, 1, 3), (1, 2, 1), (1, 5, 1), (1, 3, 4), (1, 4, 5), (1, 0, 2), (1, 2, 2), (1, 2, 6), (1, 2, 0), (1, 6, 0)]
p=7
def detn(a,b,c): return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))
n=len(B)
col=set(t for t in itertools.combinations(range(n),3) if detn(*[B[i] for i in t])%p==0)
# find frame
for fr in itertools.combinations(range(n),4):
    if all(t not in col for t in itertools.combinations(fr,3)): break
print('frame',fr)
FR=[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
vars_=[]; P={}
for k,i in enumerate(fr): P[i]=[str(c) for c in FR[k]]
for i in range(n):
    if i in P: continue
    P[i]=[f'x{i}',f'y{i}',f'z{i}']; vars_+=P[i]
def D(a,b,c): return f'det(matrix(ideal({",".join(a+b+c)}),3,3))'
gens=[D(P[a],P[b],P[c]) for (a,b,c) in col]
nonc=[t for t in itertools.combinations(range(n),3) if t not in col]
char=sys.argv[1]
s=f'ring r=({char}),({",".join(vars_)}),dp;\noption(redSB);\nLIB "elim.lib";\nideal I='+",".join(gens)+";\nI=std(I);\n"
s+="list Dl=list("+",".join(D(P[a],P[b],P[c]) for a,b,c in nonc)+");\n"
s+="int k; for(k=1;k<=size(Dl);k++){ I=sat(I,Dl[k]); I=std(I); if(deg(I[1])==0){print(\"UNIT\");quit;} }\nprint(\"NONUNIT\");print(dim(I));quit;\n"
out=subprocess.run(['Singular','-q'],input=s,capture_output=True,text=True,timeout=600).stdout
print(char,out[-300:])
