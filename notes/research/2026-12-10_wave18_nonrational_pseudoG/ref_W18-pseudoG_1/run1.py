import sys, random
from chk import *
def load(fn):
    return [tuple(int(t) for t in l.split()[:3]) for l in open(fn) if l.strip() and l[0]!='#']
def maxsec(S,p):
    return max(sum(1 for P in S if onl(P,l,p)) for l in allpts(p)), min(sum(1 for P in S if onl(P,l,p)) for l in allpts(p))
for fn,p in [('/home/user/erdos-1159/results/q7_cap4.txt',7),('/home/user/erdos-1159/results/q11_cap4.txt',11),('/home/user/erdos-1159/results/q13_cap5.txt',13)]+[('/home/user/erdos-1159/results/test_sets/'+f,7) for f in ['q7_cap4_k5_s16.txt','q7_cap4_k6_s20.txt']]:
    S=[norm(P,p) for P in load(fn)]
    C,mn=maxsec(S,p)
    r=full(S,p,C)
    print(fn.split('/')[-1],p,len(S),'cap',C,'min',mn,'tangents',len(r),'fail',r.count(False))
random.seed(1)
for p in [5,7,11,13]:
    tot=0;bad=0
    for trial in range(15):
        k=random.randint(p+2,3*p)
        S=random.sample(allpts(p),k)
        C,mn=maxsec(S,p)
        r=full(S,p,max(C,1)); tot+=len(r); bad+=r.count(False)
    print('random p',p,'tangent cases',tot,'fail',bad)
