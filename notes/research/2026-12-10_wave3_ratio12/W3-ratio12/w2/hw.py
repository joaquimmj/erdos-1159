import json,sys,subprocess
from pgp import *
from gen import affine
from tst import minimal
p=int(sys.argv[1]); P,idx,Lines=build(p)
cnt=0
for S in json.load(open(sys.argv[2])):
    if len(S)!=int(sys.argv[3]) or not minimal(S,Lines): continue
    cnt+=1
    if cnt>int(sys.argv[4]): break
    aff,ld=affine(S,p,P,Lines)
    s1="ring r0=%d,(T,m),dp; poly H=1;\n"%p
    for a,b in aff: s1+="H=H*(T+%d*m-%d);\n"%(a,b)
    s1+='''ideal II=T^%d-T,m^%d-m; list L=division(H,II); matrix Q=L[1]; poly g0=Q[1,1]; poly k0=Q[2,1];
ring r=(%d,c),(T,m),dp; poly v1=-imap(r0,k0)+c*(T^%d-T); poly v2=imap(r0,g0)+c*(m^%d-m);
proc der(poly f){return(v1*diff(f,T)+v2*diff(f,m));}
poly w1=T; poly w2=m; int i; for(i=1;i<=%d;i++){w1=der(w1);w2=der(w2);}
poly D=v1*w2-v2*w1;
// collect gcd of coefficients (polys in c)
number g=leadcoef(D); poly DD=D-lead(D);
while(DD!=0){ g=gcd(g,leadcoef(DD)); DD=DD-lead(DD);}
print("GCD "+string(g));
quit;
'''%(p,p,p,p,p,p)
    open("tmphw.sing","w").write(s1)
    out=subprocess.run(["Singular","-q","tmphw.sing"],capture_output=True,text=True)
    print(len(S),max(ld),out.stdout.strip()[:200],out.stderr[:200])
