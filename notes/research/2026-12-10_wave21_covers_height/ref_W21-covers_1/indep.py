import sys, json, itertools, numpy as np
sys.path.insert(0,'../W21-covers')
from formalG import load, formal_G
S=json.load(open('/home/user/erdos-1159/notes/research/2026-12-10_wave19_charfilter_proofmining/W19-charfilter/sets_q27.json'))[0]
def closedG(n,verts,conics,a,c):
    N=len(conics); k=np.array([v[1] for v in verts])
    G=3*N*c*2-(a*n+2*c*N)**2
    Cp=np.zeros(len(verts))
    for o in conics: Cp[o]+=c
    for i in range(len(verts)):
        W=a*k[i]+Cp[i]
        if k[i]>=3 or Cp[i]>0:
            b=min(max(2-W/2,0),1); G+=0.75*W*W+(b+W/2-2)**2
        else: G+=3*a*a
    for o in conics: G+=3*a*c*(2*n-k[o].sum())
    sets=[set(o) for o in conics]
    for x,y in itertools.combinations(sets,2): G+=3*c*c*(4-len(x&y))
    return G
for w in (85,81):
    n,verts,conics=load(27,S,'../W21-covers/q27_rich.txt',w)
    from collections import Counter
    prof=Counter(v[1] for v in verts); DH=prof[2]+0.75*prof[3]-n
    print(w,len(conics),n,dict(prof),DH)
    for a,c in [(0.905,0.22),(0.95,0.05),(1,0.1),(0.8,0.3)]:
        print(a,c,closedG(n,verts,conics,a,c),formal_G(n,verts,conics,DH,a,[c]*len(conics)))
