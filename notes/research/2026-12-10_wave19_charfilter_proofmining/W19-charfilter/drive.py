import json, subprocess, itertools, sys
from fractions import Fraction
def prep(n,lines):
    same={}
    for l in lines:
        for a,b in itertools.combinations(l,2): same[(a,b)]=same[(b,a)]=tuple(l)
    def col(a,b,c): return (a,b) in same and c in same[(a,b)]
    frame=None
    for F in itertools.combinations(range(n),4):
        if not any(col(*t) for t in itertools.combinations(F,3)): frame=list(F); break
    if frame is None:
        for F in itertools.combinations(range(n),3):
            if not col(*F): frame=list(F); break
    if frame is None: return None
    ordl=list(frame); rest=[v for v in range(n) if v not in ordl]
    while rest:
        # pick point constrained by a placed pair if possible
        best=None
        for v in rest:
            c=sum(1 for a,b in itertools.combinations(ordl,2) if col(a,b,v))
            if best is None or c>best[0]: best=(c,v)
        ordl.append(best[1]); rest.remove(best[1])
    s='%d %d\n'%(n,len(lines))+''.join('%d %s\n'%(len(l),' '.join(map(str,l))) for l in lines)+'%d %s\n'%(len(frame),' '.join(map(str,ordl)))
    return s,len(frame)
def counts(q,items):
    inp=''.join(s for s,_ in items)
    out=subprocess.run(['./count','inc_q%d.bin'%q],input=inp,capture_output=True,text=True).stdout.split()
    res=[]
    for (s,nf),c in zip(items,out):
        c=int(c)
        res.append(Fraction(c) if nf==4 else Fraction(c,(q-1)**2))
    return res
if __name__=='__main__':
    M=json.load(open(sys.argv[1])); nlist=[int(x) for x in sys.argv[2].split(',')]; qs=[int(x) for x in sys.argv[3].split(',')]
    out={}
    for n in nlist:
        for idx,lines in enumerate(M[str(n)]):
            p=prep(n,lines)
            if p is None: continue
            out['%d_%d'%(n,idx)]={'lines':lines,'nfix':p[1],'counts':{}}
    keys=list(out)
    for q in qs:
        items=[prep(int(k.split('_')[0]),out[k]['lines']) for k in keys]
        r=counts(q,items)
        for k,c in zip(keys,r): out[k]['counts'][q]=str(c)
        print('done q',q,flush=True)
    json.dump(out,open(sys.argv[4],'w'),indent=0)
