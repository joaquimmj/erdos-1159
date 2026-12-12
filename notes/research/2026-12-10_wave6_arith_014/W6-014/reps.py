import sys
from gen014 import jinv
p=int(sys.argv[1]); d={}
for l in range(2,p): d.setdefault(jinv(l,p),[]).append(l)
for j in sorted(d): print(j, d[j][0], d[j])
