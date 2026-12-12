import sys, json, numpy as np, itertools
from formalG import load, formal_G
def nef(n,verts,conics,a,c):
    k=np.array([v[1] for v in verts]); Cp=np.zeros(len(verts))
    for o in conics: Cp[o]+=c
    W=a*k+Cp; blown=(k>=3)|(Cp>0); b=np.clip(2-W/2,0,1); m=np.where(blown,W-1-b,0)
    lam=a*n+2*c*len(conics)-3
    # lines: vertices on line i  -> need incidence; verts carry (coords,k,lineindex j) ; line i of arrangement = point S_i
    return lam, m
S=json.load(open('/home/user/erdos-1159/notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter/sets_q27.json'))[0]
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter')
from gf import PG
G=PG(27)
n,verts,conics=load(27,S,'q27_rich.txt',85)
a,c=0.905,0.22
print("G",formal_G(n,verts,conics,12.0,a,[c]*26))
lam,m=nef(n,verts,conics,a,c)
print("lambda",lam,"min m_p",m.min())
onl=[[vi for vi,v in enumerate(verts) if P in G.L[v[2]]] for P in S]
print("min (K+D).L'",min(lam-m[o].sum() for o in onl))
print("min (K+D).C'",min(2*lam-m[o].sum() for o in conics))
