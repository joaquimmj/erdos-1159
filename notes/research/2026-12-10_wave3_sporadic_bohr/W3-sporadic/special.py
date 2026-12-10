"""For a G-invariant set (union of G-orbits), report each orbit's point-stabiliser order and the excess E,
and test stability of E of the 'same' configuration across primes (identify orbits by stabiliser structure)."""
import sys, json, collections
import numpy as np
import groups3 as GR
from pg import coords, incid, index_of
from orbsat import orbits_of
def stab_orders(p,G,co,orbs):
    imgs=[]
    for g in G:
        im=(g@co.T)%p; imgs.append(np.array([index_of(v,p) for v in im.T]))
    imgs=np.array(imgs)
    res=[]
    for O in orbs:
        P=O[0]; st=int((imgs[:,P]==P).sum())
        # element orders in stabiliser
        res.append(st)
    return res,imgs
def excess(M,S):
    L=M[S].sum(0); return int(np.maximum(L-1,0).sum()), L
if __name__=='__main__':
    name=sys.argv[1]; f=sys.argv[2]
    d=json.load(open(f)); p=d['p']; S=set(d['points'])
    G=getattr(GR,name)(p); co=coords(p); _,M=incid(p)
    orbs,_=orbits_of(p,G,co); st,_=stab_orders(p,G,co,orbs)
    used=[(len(O),st[i]) for i,O in enumerate(orbs) if O[0] in S]
    print(f'{f}: p={p} |S|={len(S)} orbits used (size,stab)={used}')
    E,L=excess(M,sorted(S)); m=len(S)
    print(f'  E={E}; quadratic q^2-(m-1)q+(E-m+1): roots', [q for q in range(1,4*m) if q*q-(m-1)*q+(E-m+1)==0])
