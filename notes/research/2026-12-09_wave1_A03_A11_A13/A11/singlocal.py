import sys, ast, subprocess, flint
from theta import theta
from pg import inc
def tostr(poly):
    s=str(poly)
    return s.replace('^','^') if s else '0'
def run(p,S,tag):
    ctx,(x,y,z),F,(a,b,c),k,P,Ss=theta(p,S)
    V=(b,c,a)
    W=[V[1]*z-V[2]*y, V[2]*x-V[0]*z, V[0]*y-V[1]*x]
    loads={}
    Pl,L=inc(p)
    for j,u in enumerate(Pl):
        loads[u]=len(Ss.intersection(L[j]))
    # dual: point u of dual plane <-> original line u; multiplicity m_u = load
    lines=[f"ring R0={p},(x,y,z),dp;","option(redSB);",f"ideal J={tostr(W[0])},{tostr(W[1])},{tostr(W[2])};",
           "ideal Js=sat(J,maxideal(1))[1];","int tot=vdim(std(Js));" if False else "",
           "ideal G=std(Js); print(\"dim \"+string(dim(G))+\" deg \"+string(mult(G)));"]
    out=[]
    for u in Pl:
        # change coords so u -> (0,0,1): find matrix with third column u
        # pick e1,e2 completing basis
        import itertools
        basis=None
        for e1 in [(1,0,0),(0,1,0),(0,0,1)]:
            for e2 in [(1,0,0),(0,1,0),(0,0,1)]:
                Mx=[[e1[r],e2[r],u[r]] for r in range(3)]
                det=(Mx[0][0]*(Mx[1][1]*Mx[2][2]-Mx[1][2]*Mx[2][1])-Mx[0][1]*(Mx[1][0]*Mx[2][2]-Mx[1][2]*Mx[2][0])+Mx[0][2]*(Mx[1][0]*Mx[2][1]-Mx[1][1]*Mx[2][0]))%p
                if det: basis=Mx;break
            if basis: break
        # substitution x_old = sum basis[r][c]*new_c, new=(X,Y,1)
        sub=[f"({basis[r][0]})*X+({basis[r][1]})*Y+({basis[r][2]})" for r in range(3)]
        out.append((u,loads[u],sub))
    script=["LIB \"elim.lib\";",f"ring R0={p},(x,y,z),dp;",f"ideal J={tostr(W[0])},{tostr(W[1])},{tostr(W[2])};",
            "ideal G=std(sat(J,maxideal(1))[1]); print(\"GLOBAL dim \"+string(dim(G))+\" mult \"+string(mult(G)));",
            f"ring R1={p},(X,Y),ds;"]
    for (u,m,sub) in out:
        script.append(f"map f{abs(hash(u))%10**8}=R0,{sub[0]},{sub[1]},{sub[2]};")
        script.append(f"ideal I=f{abs(hash(u))%10**8}(J); print(\"PT {u[0]} {u[1]} {u[2]} m {m} len \"+string(vdim(std(I))));")
    script.append("quit;")
    open(f'sing_{tag}.sing','w').write("\n".join(script))
    r=subprocess.run(['Singular','-q',f'sing_{tag}.sing'],capture_output=True,text=True,timeout=600)
    return r.stdout, r.stderr[-500:], k
if __name__=="__main__":
    p=int(sys.argv[1]); 
    from collections import defaultdict
    for li,line in enumerate(open(sys.argv[2])):
        S=ast.literal_eval(line)
        o,e,k=run(p,S,f"{p}_{li}")
        stats=defaultdict(lambda: defaultdict(int)); tot=0
        for l in o.splitlines():
            if l.startswith('PT'):
                t=l.split(); m=int(t[5]); ln=int(t[7]); stats[m][ln]+=1; tot+=ln if ln>0 else 0
            elif l.startswith('GLOBAL'): print(l)
        print('p',p,'s',len(S),'k',k,'k^2+k+1',k*k+k+1,'rational total len',tot,{m:dict(v) for m,v in sorted(stats.items())})
        if e.strip(): print('ERR',e)
