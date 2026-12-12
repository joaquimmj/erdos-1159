import sys,os,glob,json,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pg import *
import numpy as np
def sets():
    out=[]
    for line in open('scan_out.txt'):
        p,s,mx,f=line.split()
        if int(mx)==5: out.append((int(p),f,'repo'))
    for f in glob.glob('raw/*.txt'):
        p=int(f.split('_p')[1].split('_')[0]); out.append((p,f,'ls'))
    for f in glob.glob('rawg/*.txt'):
        p=int(f.split('_p')[1].split('_')[0]); out.append((p,f,'gsat:'+f.split('_')[2]))
    return out
def analyze(p,S):
    pts,P,idx,inc=plane(p)
    L,v=loads(S,p)
    if L.min()<1 or L.max()>5: return None
    I=inc.astype(np.int8)
    # point profiles: for each point, number of i-secants through it
    prof=np.stack([ (I[L==i].sum(0)) for i in range(1,6)],1)  # N x 5
    inS=v.astype(bool)
    t=[int((L==i).sum()) for i in range(1,6)]
    five=np.nonzero(L==5)[0]
    c5=I[five].sum(0)  # number of 5-secants through each point
    sig=(len(S),tuple(t),tuple(sorted(map(tuple,prof[inS]))),tuple(sorted(map(tuple,prof[~inS]))))
    # dual of 5-secants: max number of concurrent 5-secants, whether 5-secants cover all points
    return dict(p=p,s=int(v.sum()),t=t,
        c5_on=collections.Counter(c5[inS].tolist()), c5_off=collections.Counter(c5[~inS].tolist()),
        cover5=bool((c5>0).all()), maxconc5=int(c5.max()) if len(five) else 0,
        a=prof[inS], b=prof[~inS], sig=hash(sig), E=3*t[1]+4*t[2]+3*t[3])
if __name__=='__main__':
    seen={}; rows=[]
    for p,f,src in sets():
        try: S=load(f,p)
        except Exception: continue
        r=analyze(p,S)
        if r is None: continue
        key=(p,r['sig'])
        if key in seen: continue
        seen[key]=f; r['file']=f; r['src']=src; rows.append(r)
    import pickle; pickle.dump(rows,open('rows.pkl','wb'))
    print(len(rows),'inequivalent (by invariant signature)')
    c=collections.Counter((r['p']) for r in rows); print(sorted(c.items()))
