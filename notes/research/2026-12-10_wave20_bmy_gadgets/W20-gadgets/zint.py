from real import *
import sys,ast
def zideal(B,p,timeout=600):
    n,L,col=matroid(B,p)
    fr,P,vars=param(n,L,col)
    gens=[]
    for v in L:
        for c in v[2:]: gens.append(det3(P[v[0]],P[v[1]],P[c]))
    s=f'ring r=integer,({",".join(vars)}),dp;\noption(redSB);\n'
    s+="ideal I="+(",".join(gens))+";\nI=std(I);\nint k;for(k=1;k<=size(I);k++){if(deg(I[k])==0){print(\"CONST\");print(I[k]);}}\nprint(\"SIZE\");print(size(I));quit;\n"
    return run(s,timeout),P,L
if __name__=="__main__":
    B=ast.literal_eval(sys.argv[1]); p=int(sys.argv[2])
    out,P,L=zideal(B,p); print(out)
