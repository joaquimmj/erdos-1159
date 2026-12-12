import json,sys,subprocess
from pgp import *
from gen import *
p=int(sys.argv[1]); P,idx,Lines=build(p)
sols=json.load(open(sys.argv[2])); k=int(sys.argv[3])
S=sols[k]; aff,ld=affine(S,p,P,Lines)
extra='''
if(D==0){ poly f=w1/v1; if(w1-f*v1!=0){"ERRf";} "f:"; deg(f); f; factorize(f);} else {"notpclosed";}
quit;
'''
open("tmp.sing","w").write(sing_script(aff,p,extra))
print("s",len(S),"maxload",max(ld))
print(subprocess.run(["Singular","-q","tmp.sing"],capture_output=True,text=True).stdout)
