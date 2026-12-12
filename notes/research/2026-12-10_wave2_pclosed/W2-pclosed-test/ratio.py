# Necessary condition for p-closedness: at every nondegenerate singular point (over Fbar_p) the eigenvalue ratio is in F_p.
import json,sys,subprocess
from fol import *
from sing import polystr
from cls2 import classes
def script(p,vT,vm):
    return f"""LIB "primdec.lib"; ring r=({p}),(T,m),dp; option(redSB);
poly vT={polystr(vT)}; poly vm={polystr(vm)};
ideal I=vT,vm; ideal Is=std(I); int mil=vdim(Is);
list L=minAssGTZ(I);
poly tr=diff(vT,T)+diff(vm,m); poly de=diff(vT,T)*diff(vm,m)-diff(vT,m)*diff(vm,T);
int i; int k; int bad=0; int badpts=0; int deg0=0; int totpts=0; int nrat=0;
for(i=1;i<=size(L);i++){{
  ideal P=std(L[i]); int dg=vdim(P); totpts=totpts+dg; if(dg==1){{nrat=nrat+1;}}
  if(reduce(de,P)==0){{deg0=deg0+dg;}}
  else {{
    poly E=1;
    for(k=1;k<={p-1};k++){{ E=reduce(E*(k*tr^2-(1+k)^2*de),P); }}
    if(E!=0){{bad=bad+1; badpts=badpts+dg;}}
  }}
}}
print(string(mil)+" "+string(totpts)+" "+string(nrat)+" "+string(deg0)+" "+string(bad)+" "+string(badpts));
quit;"""
if __name__=="__main__":
    q=int(sys.argv[1]); F=Field(q); pts,idx,lines=pg(F)
    rows=classes(q,sys.argv[2:])
    for r in sorted(rows,key=lambda r:(r['s'],r['cap'])):
        aff,vT,vm,d=setup(F,r['S'],pts,lines)
        out=subprocess.run(['Singular','-q'],input=script(q,vT,vm),capture_output=True,text=True,timeout=600).stdout.split()
        mil,tot,nrat,deg0,bad,badpts=out[-6:]
        print(q,r['s'],r['d'],r['cap'],'PC' if r['pclosed']==True else 'notPC','| affMilnor',mil,'sing pts(geom)',tot,'rational',nrat,'degenerate',deg0,'| ratio∉F_p comps',bad,'pts',badpts,flush=True)
