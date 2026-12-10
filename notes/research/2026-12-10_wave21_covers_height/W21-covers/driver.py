import sys, json, subprocess, numpy as np
from collections import Counter
from prep import prep
from formalG import load, formal_G
def run(q,S,tag,extra=0):
    n=len(S); prof,mx,cnt=prep(q,S,tag+'.in')
    thr=int(np.floor(4*n/3+4))+1 - extra
    out=subprocess.run(['./conicq',tag+'.in',str(thr)],capture_output=True,text=True).stdout
    open(tag+'_rich.txt','w').write("\n".join(l for l in out.splitlines() if l.startswith('R3')))
    last=[l for l in out.splitlines() if not l.startswith('R3')]
    DH=prof[2]+0.75*prof[3]-n
    n_,verts,conics=load(q,S,tag+'_rich.txt',thr)
    best=(0,None,None)
    if conics:
        for a in np.linspace(0.5,1,26):
            for c in np.linspace(0,0.5,51):
                g=formal_G(n,verts,conics,DH,a,[c]*len(conics))
                if g<best[0]: best=(round(g,3),round(a,3),round(c,3))
    print(tag,"n",n,"prof",dict(sorted(prof.items())),"DH",DH,"auxline max",mx,"(thr %.1f)"%(2*n/3),"| conic thr",thr,"#rich",len(conics),Counter(int(sum(verts[i][1] for i in o)) for o in conics),"|",last[0],"| minG",best,flush=True)
    return best
if __name__=="__main__":
    q=int(sys.argv[1]); d=json.load(open(sys.argv[2]))
    idx=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(len(d))
    for i in idx:
        run(q,d[i],'p%d_%d'%(q,i))
