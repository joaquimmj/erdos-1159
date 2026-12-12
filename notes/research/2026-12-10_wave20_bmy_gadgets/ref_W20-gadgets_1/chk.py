import itertools,subprocess,sys,json
def run(B,p,char=0):
    def detn(a,b,c): return (a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))
    n=len(B)
    col=set(t for t in itertools.combinations(range(n),3) if detn(*[B[i] for i in t])%p==0)
    fr=next(fr for fr in itertools.combinations(range(n),4) if all(t not in col for t in itertools.combinations(fr,3)))
    FR=[(1,0,0),(0,1,0),(0,0,1),(1,1,1)]
    vs=[];P={}
    for k,i in enumerate(fr): P[i]=[str(c) for c in FR[k]]
    for i in range(n):
        if i not in P: P[i]=[f'x{i}',f'y{i}',f'z{i}']; vs+=P[i]
    D=lambda a,b,c: f'det(matrix(ideal({",".join(P[a]+P[b]+P[c])}),3,3))'
    nonc=[t for t in itertools.combinations(range(n),3) if t not in col]
    s=f'ring r=({char}),({",".join(vs)}),dp;\nLIB "elim.lib";\nideal I='+",".join(D(*t) for t in col)+";\nI=std(I);\n"
    s+="list Dl=list("+",".join(D(*t) for t in nonc)+");\n"
    s+="int k; for(k=1;k<=size(Dl);k++){ I=std(sat(I,Dl[k])); if(deg(I[1])==0){print(\"UNIT\");quit;} }\nprint(\"NONUNIT\");quit;\n"
    out=subprocess.run(['Singular','-q'],input=s,capture_output=True,text=True,timeout=900).stdout.strip()
    # lines with >=3 pts
    return out,len(col)
fn,want=sys.argv[1],sys.argv[2]
best=None
for l in open(fn):
    if l.startswith('{'):
        d=json.loads(l); m=d.get('min',d.get('size'))
        if str(m)==want: best=d;break
p=best.get('p') or int(sys.argv[3])
print(fn,p,len(best['pts']),run([tuple(x) for x in best['pts']],p,0), run([tuple(x) for x in best['pts']],p,p))
