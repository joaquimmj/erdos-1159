import sys, ast, subprocess
from theta import theta
p=int(sys.argv[1])
for li,line in enumerate(open(sys.argv[2])):
    S=ast.literal_eval(line)
    ctx,(x,y,z),F,(a,b,c),k,P,Ss=theta(p,S)
    V=(b,c,a); W=[V[1]*z-V[2]*y, V[2]*x-V[0]*z, V[0]*y-V[1]*x]
    sc=[f"ring R0={p},(x,y,z),dp;",f"ideal J={W[0]},{W[1]},{W[2]};","ideal G=std(J);",
        "print(\"dim \"+string(dim(G))+\" deg \"+string(mult(G)));"]
    for r in (1,2):
        q=p**r
        sc.append(f"ideal Iq=x^{q}*y-x*y^{q},y^{q}*z-y*z^{q},z^{q}*x-z*x^{q};")
        sc.append(f"ideal Gq=std(J+Iq); print(\"r {r} deg \"+string(mult(Gq)) + \" dim \"+string(dim(Gq)));")
    sc.append("quit;")
    open('g.sing','w').write("\n".join(sc))
    r=subprocess.run(['Singular','-q','g.sing'],capture_output=True,text=True,timeout=900)
    print('s',len(S),'k',k,'k2k1',k*k+k+1, r.stdout.replace('\n',' | '), r.stderr[-300:],flush=True)
