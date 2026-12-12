import sys
from flag import Flag, tvec
q=int(sys.argv[1]); s=int(sys.argv[2])
for t3 in range(0,200):
    t=tvec(q,s,t3)
    if t is None: continue
    for mn in (True, False):
        F=Flag(q,s,t,minimal=mn)
        print(s,t3,'minimal' if mn else 'nonmin','LP',F.solve(False,60)[0],'INT',F.solve(True,60)[0])
