from nu_check import *
import sys
t=int(sys.argv[1]); e=int(sys.argv[2])
for p in map(int,sys.argv[3:]):
    g=prim_root(p); nc=9 if e==3 else 6
    kaps=[pow(g,e*i,p) for i in range(1,nc+1)]
    run(p,t,e,[(k,{0}) for k in kaps])
