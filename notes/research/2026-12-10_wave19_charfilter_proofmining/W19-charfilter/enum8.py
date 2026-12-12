import json, sys, subprocess
sys.path.insert(0,'.')
from matroids import extensions
from drive import prep
M=json.load(open('matroids_upto7.json'))
cands=[]
for lines in M['7']:
    for nl in extensions(7,[list(l) for l in lines]):
        cands.append(nl)
# cheap dedupe by invariant signature + exact relabel-free duplicates
def inv(n,lines):
    deg=[0]*n
    for l in lines:
        for v in l: deg[v]+=1
    return (tuple(sorted(len(l) for l in lines)), tuple(sorted(deg)))
items=[]; seenexact=set()
for nl in cands:
    key=tuple(sorted(tuple(sorted(l)) for l in nl))
    if key in seenexact: continue
    seenexact.add(key)
    p=prep(8,nl)
    if p is None or p[1]!=4: continue
    items.append((nl,p))
print('candidates',len(items),file=sys.stderr)
QS=[3,9,27,4,5,7,8,11,13,16,19,25]
res={}
for q in QS:
    r=subprocess.run(['./exist','inc_q%d.bin'%q,'x'],input=''.join(p[0] for _,p in items),capture_output=True,text=True).stdout.split()
    res[q]=[int(x)>0 for x in r]; print('q',q,sum(res[q]),file=sys.stderr,flush=True)
found={}
for i,(nl,p) in enumerate(items):
    pat=tuple(res[q][i] for q in QS)
    c3=any(pat[:3]); other=any(pat[3:])
    if c3 and not other:
        found.setdefault(inv(8,nl),nl)
    if not c3 and not other: pass
print('char3-forcing 8-point (up to invariant):',len(found))
for k,v in found.items(): print(k,v)
