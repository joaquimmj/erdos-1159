import sys
sys.path.insert(0,'/home/user/erdos-1159/notes/research/2026-12-10_wave16_nearcube_ratio_cap5data/W16-nearcube')
from core import *
from load import allsets
import flint
from collections import Counter, defaultdict

def setup(p,S,li,P=None,L=None):
    if P is None: P,L=inc(p)
    Ss=set(S)
    P0=[j for j in L[li] if j in Ss][0]
    # line coefficient vector: line li is dual of point P[li]
    u=P[li]
    aff,inf=affine_coords(p,S,u,P[P0])
    ctx,R=redei(p,aff)
    G,H,rem=split(p,ctx,R)
    assert not rem
    return aff,ctx,R,G,H

def univ(p,D,ctx):
    # D poly in M only -> nmod_poly
    dd=D.to_dict(); n=max([k[1] for k in dd]) if dd else 0
    co=[0]*(n+1)
    for k,c in dd.items():
        assert k[0]==0; co[k[1]]=int(c)
    return flint.nmod_poly(co,p)

def secstats(p,aff):
    # lines y=mx+c, count loads
    cnt=Counter()
    for m in range(p):
        for (a,b) in aff:
            cnt[(m,(b-m*a)%p)]+=1
    t=Counter()
    for m in range(p):
        for c in range(p):
            t[cnt[(m,c)]]+=1
    return t,cnt
