# independent verifier: pure python, lines enumerated as normalized dual vectors, points from coordinates
import json,sys
d=json.load(open(sys.argv[1])); p=d['p']; S=d['S']
def pt(i):
    if i<p*p: return (i//p,i%p,1)
    if i<p*p+p: return (i-p*p,1,0)
    return (1,0,0)
pts=[pt(i) for i in S]; assert len(set(pts))==len(pts)
lines=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
assert len(lines)==p*p+p+1
loads=[sum(1 for (a,b,c) in pts if (a*l[0]+b*l[1]+c*l[2])%p==0) for l in lines]
from collections import Counter
print('p',p,'|S|',len(S),'min load',min(loads),'max load',max(loads),'load distribution',sorted(Counter(loads).items()))
