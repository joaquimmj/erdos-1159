import json,sys,subprocess
from pgp import *
from gen import *
from collections import Counter
def minimal(S,Lines):
    s=set(S)
    for x in S:
        # x essential iff some line through x is tangent
        if not any(x in L and sum(1 for i in L if i in s)==1 for L in Lines): return False
    return True
def status(S,p,P,Lines):
    aff,ld=affine(S,p,P,Lines)
    extra='''
string sp="no"; if(D==0){ poly f=w1/v1; if(f==1){sp="vp=v";} else { if(deg(f)==0){sp="vp=cv";} else {sp="pclosed";}}}
print("RES "+sp);
quit;
'''
    open("tmp%d.sing"%p,"w").write(sing_script(aff,p,extra))
    out=subprocess.run(["Singular","-q","tmp%d.sing"%p],capture_output=True,text=True).stdout
    return [l for l in out.split("\n") if l.startswith("RES")][0][4:]
if __name__=="__main__":
    p=int(sys.argv[1]); P,idx,Lines=build(p)
    res=Counter()
    for fn in sys.argv[2:]:
        for S in json.load(open(fn)):
            ld=loads(S,Lines)
            res[(len(S),max(ld),'min' if minimal(S,Lines) else 'nonmin',status(S,p,P,Lines))]+=1
    for k,v in sorted(res.items()): print(k,v)
