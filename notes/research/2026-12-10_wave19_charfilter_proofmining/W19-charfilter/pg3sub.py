import sys, itertools, json, subprocess
sys.path.insert(0,'.')
from gf import PG
from drive import prep
G3=PG(3)
def matroid_of(sub):
    lab={P:i for i,P in enumerate(sub)}
    lines=[]
    for l in G3.L:
        I=[lab[P] for P in l if P in lab]
        if len(I)>=3: lines.append(sorted(I))
    return lines
QS=[4,5,7,8,11,13,16,19,25,9,27]
res=[]
items=[]
for k in range(int(sys.argv[1]),int(sys.argv[2])+1):
    for sub in itertools.combinations(range(13),k):
        lines=matroid_of(sub)
        p=prep(k,lines)
        if p is None or p[1]!=4: continue
        items.append((sub,lines,p))
print(len(items),file=sys.stderr)
# dedupe by sorted line-size signature + brute canonical is skipped; dedupe exact matroid up to PGL(3,3) via orbit min
import numpy as np
mats=[]
for M in itertools.product(range(3),repeat=9):
    A=np.array(M).reshape(3,3)
    if round(np.linalg.det(A))%3==0: continue
    mats.append(A)
perms=set()
from gf import normalize
for A in mats:
    perm=tuple(G3.idx[normalize(G3.F,tuple(int(x)%3 for x in A.dot(np.array(v))))] for v in G3.P)
    perms.add(perm)
perms=list(perms); print('group',len(perms),file=sys.stderr)
seen={}; uniq=[]
for sub,lines,p in items:
    key=min(tuple(sorted(pm[i] for i in sub)) for pm in perms)
    if key in seen: continue
    seen[key]=1; uniq.append((sub,lines,p))
print('orbits',len(uniq),file=sys.stderr)
out=[]
cnts={}
for q in QS:
    inp=''.join(p[0] for _,_,p in uniq)
    r=subprocess.run(['./count','inc_q%d.bin'%q],input=inp,capture_output=True,text=True).stdout.split()
    cnts[q]=list(map(int,r)); print('q',q,file=sys.stderr)
for i,(sub,lines,p) in enumerate(uniq):
    row={q:cnts[q][i] for q in QS}
    out.append({'sub':sub,'n':len(sub),'lines':lines,'counts':row})
json.dump(out,open('pg3sub_%s_%s.json'%(sys.argv[1],sys.argv[2]),'w'))
for o in out:
    nz=[q for q in QS if o['counts'][q]>0 and q not in (9,27)]
    tag='CHAR3-FORCING' if not nz else ''
    print(o['n'],len(o['lines']),[len(l) for l in o['lines']],o['counts'],tag)
