import json,sys,subprocess
from fractions import Fraction as Fr
from collections import Counter
from pgp import *
from gen import *
def sing_data(aff,p):
    s1="ring r=%d,(T,m),dp; poly H=1;\n"%p
    for a,b in aff: s1+="H=H*(T+%d*m-%d);\n"%(a,b)
    s1+='''ideal II=T^%d-T,m^%d-m; list L=division(H,II); matrix Q=L[1]; poly v1=-Q[2,1]; poly v2=Q[1,1];
int d=deg(v1); if(deg(v2)>d){d=deg(v2);}
poly tr=diff(v1,T)+diff(v2,m); poly dt=diff(v1,T)*diff(v2,m)-diff(v1,m)*diff(v2,T);
ideal I=std(ideal(v1,v2));
print("AFF total "+string(vdim(I))+" d "+string(d));
print("AFF det0 "+string(vdim(std(I+dt))));
int k; for(k=0;k<%d;k++){ print("AFF kappa "+string(k)+" "+string(vdim(std(I+ideal(tr^2-k*dt))))); }
ring r2=%d,(T,m,z),dp;
poly V1=imap(r,v1); poly V2=imap(r,v2);
V1=homog(V1,z)*z^(d-deg(V1)); V2=homog(V2,z)*z^(d-deg(V2));
ring r3=%d,(u,w),dp;
map ph=r2,1,w,u; poly Ph=ph(V1); poly Qh=ph(V2);
poly a=-u*Ph; poly b=Qh-w*Ph;
print("INFline "+string(subst(b,u,0)));
poly tr2=diff(a,u)+diff(b,w); poly dt2=diff(a,u)*diff(b,w)-diff(a,w)*diff(b,u);
ideal J=std(ideal(a,b,u));
print("INF pts "+string(vdim(J))+" mult "+string(vdim(std(ideal(a,b)))));
for(k=0;k<%d;k++){ print("INF kappa "+string(k)+" "+string(vdim(std(J+ideal(tr2^2-k*dt2))))); }
print("INF det0 "+string(vdim(std(J+dt2))));
// last point (0:1:0): chart m=1: coords (x=T, u=z)
ring r4=%d,(x,u),dp;
map ph2=r2,x,1,u; poly P4=ph2(V1); poly Q4=ph2(V2);
// T=x/u, m=1/u : x'=(T' m - T m')/m^2 , u'=-m'/m^2 ; times u^(d-1): x'=P4 - x Q4, u'=-u Q4
poly a4=P4-x*Q4; poly b4=-u*Q4;
ideal J4=std(ideal(a4,b4,u,x));
print("ORIG4 sing "+string(vdim(J4)));
poly tr4=diff(a4,x)+diff(b4,u); poly dt4=diff(a4,x)*diff(b4,u)-diff(a4,u)*diff(b4,x);
print("ORIG4 trdet "+string(subst(subst(tr4,x,0),u,0))+" "+string(subst(subst(dt4,x,0),u,0)));
quit;
'''%(p,p,p,p,p,p,p)
    open("tmps%d.sing"%p,"w").write(s1)
    out=subprocess.run(["Singular","-q","tmps%d.sing"%p],capture_output=True,text=True)
    return out.stdout+out.stderr
if __name__=="__main__":
    p=int(sys.argv[1]); P,idx,Lines=build(p)
    S=json.load(open(sys.argv[2]))[int(sys.argv[3])]
    aff,ld=affine(S,p,P,Lines)
    print(len(S)); print(sing_data(aff,p))
