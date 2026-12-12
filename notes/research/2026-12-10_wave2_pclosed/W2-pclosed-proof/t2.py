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
if(D==0){ poly f=w1/v1; if(w1-f*v1!=0){"ERRf";} print("RES pclosed"); print(f);} else {print("RES notpclosed");}
quit;
'''
    open("tmp.sing","w").write(sing_script(aff,p,extra))
    out=subprocess.run(["Singular","-q","tmp.sing"],capture_output=True,text=True).stdout
    r=[l for l in out.split("\n") if l.startswith("RES")][0]
    f=out.split("\n")[out.split("\n").index(r)+1] if "pclosed" in r and "not" not in r else ""
    c=Counter(ld); res[(len(S),max(ld),r,f)]+=1
for k,v in sorted(res.items()): print(k,v)
