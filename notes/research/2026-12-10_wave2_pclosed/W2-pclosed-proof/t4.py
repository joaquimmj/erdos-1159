import json,sys,subprocess
from pgp import *
from gen import *
p=int(sys.argv[1]); P,idx,Lines=build(p)
S=json.load(open(sys.argv[2]))[int(sys.argv[3])]
aff,ld=affine(S,p,P,Lines)
extra='''
poly dv=diff(v1,T)+diff(v2,m);
"div:"; dv;
poly vH=v1*diff(H,T)+v2*diff(H,m);
"vH/H:"; poly cc=vH/H; cc; vH-cc*H;
"G:"; G; "K:"; K;
"div - cc:"; dv-cc;
quit;
'''
open("tmp4.sing","w").write(sing_script(aff,p,extra))
print(subprocess.run(["Singular","-q","tmp4.sing"],capture_output=True,text=True).stdout)
