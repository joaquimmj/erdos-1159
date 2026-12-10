import json,sys,subprocess
from analyze import *
def polystr(A):
    t=[]
    for i,j in zip(*np.nonzero(A)):
        t.append("%d*T^%d*m^%d"%(A[i,j],i,j))
    return "+".join(t) if t else "0"
def sing_script(p,vT,vm,extra=""):
    return f"""ring r=({p}),(T,m),dp; option(redSB);
poly vT={polystr(vT)}; poly vm={polystr(vm)};
proc V(poly g){{ return(vT*diff(g,T)+vm*diff(g,m)); }}
poly a=T; poly b=m; int i; for(i=1;i<={p};i++){{a=V(a);b=V(b);}}
poly w=vT*b-vm*a; "wedge zero:"; w==0;
poly f; if(vT!=0){{f=a/vT;}} else {{f=b/vm;}}
"deg f:"; deg(f); "factor f:"; factorize(f);
"factor vT:"; factorize(vT); "factor vm:"; factorize(vm);
{extra}
quit;"""
if __name__=="__main__":
    q=int(sys.argv[1]); F=Field(q); pts,idx,lines=pg(F)
    rows=[json.loads(l) for l in open(sys.argv[2])]
    for r in rows[int(sys.argv[3]):int(sys.argv[4])]:
        S=r['S']; aff,vT,vm,d=setup(F,S,pts,lines)
        print(r['s'],r['spec'],r['pclosed'],r.get('log_null'))
        out=subprocess.run(['Singular','-q'],input=sing_script(q,vT,vm),capture_output=True,text=True).stdout
        print(out)
