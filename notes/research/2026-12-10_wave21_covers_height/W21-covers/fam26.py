import sys, json, numpy as np, itertools
from formalG import load, formal_G
from collections import Counter
S=json.load(open('/home/user/erdos-1159/notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter/sets_q27.json'))[0]
n,verts,conics=load(27,S,'q27_rich.txt',85)
k=np.array([v[1] for v in verts])
print("N",len(conics))
for o in conics[:3]: print("composition",Counter(k[o].tolist()))
sets=[set(o) for o in conics]
print("pairwise shared",Counter(len(a&b) for a,b in itertools.combinations(sets,2)))
per=Counter(i for o in conics for i in o); print("conics per vertex by k",Counter((int(k[i]),c) for i,c in per.items()))
best=None
for a in np.linspace(0.5,1,101):
    for c in np.linspace(0,0.5,251):
        g=formal_G(n,verts,conics,12.0,a,[c]*len(conics))
        if best is None or g<best[0]: best=(g,a,c)
print("min G 26-family uniform",best)
