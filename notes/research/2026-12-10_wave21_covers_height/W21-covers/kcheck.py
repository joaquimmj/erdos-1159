import json, numpy as np
from formalG import formal_G
mult=json.load(open('klein_mult.json')); top=json.load(open('klein_conics.json'))
mx=max(x[0] for x in top if x[2]==3); rich=[t for t in top if t[2]==3 and t[0]==mx]
verts=[(None,k,i) for i,k in enumerate(mult)]
for K in [1,2]:
    for a in [0.5,0.667,0.75,0.9]:
        print(K,a,[round(formal_G(21,verts,[r[3] for r in rich[:K]],0.0,a,[c]*K),4) for c in [0,0.01,0.05,0.1,0.2]])
