import json, numpy as np
from formalG import formal_G
mult=json.load(open('klein_mult.json')); top=json.load(open('klein_conics.json'))
rich=[t[3] for t in top if t[2]==3 and t[0]==32]
verts=[(None,k,i) for i,k in enumerate(mult)]
best=None
for a in np.linspace(0,1,101):
    for c in np.linspace(0,0.2,101):
        g=formal_G(21,verts,rich,0.0,a,[c]*21)
        if best is None or g<best[0]: best=(g,a,c)
print("Klein + 21 conics (formal, generic) min G:",best)
print("check 126c(1-a) at a=.9,c=.01:",formal_G(21,verts,rich,0.0,0.9,[0.01]*21),126*0.01*0.1)
# Hesse pencil analytic check: n=12 lines, 9 4-points, N cubics: closed-form
from ident import closed
from fractions import Fraction as Fr
