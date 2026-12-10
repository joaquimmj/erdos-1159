# realization-space utilities for rank-3 configurations given as F_p point lists
import itertools,subprocess,collections,os,tempfile
from mat import *
def matroid(S,p):
    n=len(S); L=lines_of(S,p)
    col=set()
    for v in L:
        for t in itertools.combinations(v,3): col.add(t)
    return n,L,col
def det3(A,B,C):
    return f"({A[0]})*(({B[1]})*({C[2]})-({B[2]})*({C[1]}))-({A[1]})*(({B[0]})*({C[2]})-({B[2]})*({C[0]}))+({A[2]})*(({B[0]})*({C[1]})-({B[1]})*({C[0]}))"
def param(n,L,col,S=None,p=None):
    # choose frame of 4 points no 3 collinear; parametrize others with 2 vars, chart from F_p coords if given
    frame=None
    for q in itertools.combinations(range(n),4):
        if all(t not in col for t in itertools.combinations(q,3)): frame=q;break
    if frame is None: return None
    fr={frame[0]:('1','0','0'),frame[1]:('0','1','0'),frame[2]:('0','0','1'),frame[3]:('1','1','1')}
    P={};vars=[]
    for i in range(n):
        if i in fr: P[i]=fr[i];continue
        # chart: last coordinate =1 unless point lies on line frame0 frame1 (then middle=1)
        on01=tuple(sorted((frame[0],frame[1],i))) in col
        if on01: P[i]=(f'a{i}','1','0') if True else None; vars+=[f'a{i}']
        else: P[i]=(f'a{i}',f'b{i}','1'); vars+=[f'a{i}',f'b{i}']
    return frame,P,vars
def sing_script(S,p,char,extra=""):
    n,L,col=matroid(S,p)
    fr,P,vars=param(n,L,col)
    gens=[]
    for v in L:
        for c in v[2:]: gens.append(det3(P[v[0]],P[v[1]],P[c]))
    nonc=[t for t in itertools.combinations(range(n),3) if t not in col]
    s=f'LIB "elim.lib";LIB "primdec.lib";\nring r=({char}),({",".join(vars) if vars else "zz"}),dp;\noption(redSB);\n'
    s+="ideal I="+(",".join(gens) if gens else "0")+";\nI=std(I);\n"
    s+="list D=list("+",".join(det3(*[P[i] for i in t]) for t in nonc)+");\n"
    s+="int k; for(k=1;k<=size(D);k++){ if(reduce(D[k],I)==0){print(\"DEGEN\");print(k);quit;} I=std(sat(I,D[k])); if(deg(I[1])==0){print(\"UNIT\");quit;} }\n"
    s+="print(\"OK\");print(dim(I));\n"+extra+"quit;\n"
    return s,nonc,P,vars,fr
def run(s,timeout=300):
    fd,fn=tempfile.mkstemp(suffix='.sing',dir='.'); os.write(fd,s.encode()); os.close(fd)
    try:
        out=subprocess.run(['Singular','-q',fn],capture_output=True,text=True,timeout=timeout).stdout
    finally: os.remove(fn)
    return out
def realizable(S,p,char=0,timeout=300):
    s,*_=sing_script(S,p,char)
    out=run(s,timeout)
    if 'UNIT' in out or 'DEGEN' in out: return False
    if 'OK' in out: return True
    raise RuntimeError(out)
