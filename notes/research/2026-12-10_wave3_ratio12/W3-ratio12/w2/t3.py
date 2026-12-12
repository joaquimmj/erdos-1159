import json,sys,subprocess
from pgp import *
from gen import *
from collections import Counter
p=int(sys.argv[1]); P,idx,Lines=build(p)
sols=json.load(open(sys.argv[2])); n=int(sys.argv[3])
res=Counter()
for S in sols[:n]:
    aff,ld=affine(S,p,P,Lines)
    extra='''
poly cl=H*(diff(K,T)-diff(G,m))-(diff(H,T)*K-diff(H,m)*G);
// bracket [W,v] wedge v
poly W1=T^%d-T; poly W2=m^%d-m;
poly b1=W1*diff(v1,T)+W2*diff(v1,m)-(v1*diff(W1,T)+v2*diff(W1,m));
poly b2=W1*diff(v2,T)+W2*diff(v2,m)-(v1*diff(W2,T)+v2*diff(W2,m));
poly sym=b1*v2-b2*v1;
string sp="no"; if(D==0){ poly f=w1/v1; if(f==1){sp="vp=v";} else {sp="pclosed";}}
print("RES "+sp+" closed="+string(cl==0)+" sym="+string(sym==0));
quit;
'''%(p,p)
    open("tmp.sing","w").write(sing_script(aff,p,extra))
    out=subprocess.run(["Singular","-q","tmp.sing"],capture_output=True,text=True).stdout
    r=[l for l in out.split("\n") if l.startswith("RES")][0]
    res[(len(S),max(ld),r)]+=1
for k,v in sorted(res.items()): print(k,v)
