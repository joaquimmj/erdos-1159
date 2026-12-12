import pickle,sys
from collections import Counter
from geom import pg,incidence
from trivial import line_implied
q=7; F,pts,lines,idx=pg(q); n=len(pts); pl=incidence(lines,n); LS=[set(L) for L in lines]
cls,orb,inc=pickle.load(open('q7.pkl','rb'))
P0=idx[(0,0,1)]
L0=[i for i,p in enumerate(pts) if p[0]==0]; L1=[i for i,p in enumerate(pts) if p[1]==0]
units={P0:True}; units.update({i:False for i in L0 if i!=P0})
l1=lines.index(sorted(L1))
allowed=lambda l: (4,) if l==l1 else (1,2,4)
triv=[c for c in cls if line_implied(c,LS,pl,allowed,units)]
non=[c for c in cls if not line_implied(c,LS,pl,allowed,units)]
print('q7: short',len(cls),'single-line-implied',len(triv),'nontrivial',len(non))
import numpy as np
exec(open('mine7.py').read().split("P0=idx")[0].split("G=[]")[1].join(["G=[]",""]) if False else "")
