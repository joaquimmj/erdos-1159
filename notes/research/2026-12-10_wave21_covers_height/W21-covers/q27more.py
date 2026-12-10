import sys, json, numpy as np
from formalG import load, formal_G
from collections import Counter
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter')
from gf import PG
S=json.load(open('/home/user/erdos-1159/notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter/sets_q27.json'))[0]
n,verts,conics=load(27,S,'q27_rich.txt',72)
k=np.array([v[1] for v in verts]); DH=12.0
W=[int(k[o].sum()) for o in conics]
print(Counter(W))
def scan(sel,label):
    best=None
    for a in np.linspace(0.5,1,51):
        for c in np.linspace(0,0.1,101):
            g=formal_G(n,verts,[conics[i] for i in sel],DH,a,[c]*len(sel))
            if best is None or g<best[0]: best=(round(g,3),round(a,3),round(c,4))
    print(label,len(sel),best,flush=True)
scan([i for i in range(len(conics)) if W[i]==85],"w=85 only")
scan([i for i in range(len(conics)) if W[i]==81],"w=81 only")
scan([i for i in range(len(conics)) if W[i]>=81],"w>=81")
scan([i for i in range(len(conics)) if W[i]>=77],"w>=77")
scan([i for i in range(len(conics)) if W[i]>=76],"w>=76")
