import sys; sys.path.insert(0,'.')
from ell import *
import numpy as np
for p in (11,13,19):
    P,inc=plane(p)
    cl=all_cubic_classes(p,P)
    bad=0
    for lab,m in cl:
        ec=inc[:,m].sum(1)
        if m.sum()!=lab[2] or ec.max()>3: bad+=1
        flex=0
    print(p,len(j_classes(p)),len(cl),'bad',bad, sorted(set(l[2] for l,_ in cl)))
