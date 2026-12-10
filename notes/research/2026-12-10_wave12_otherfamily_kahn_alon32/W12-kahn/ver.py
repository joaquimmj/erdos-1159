import sys
p=int(sys.argv[1]); C=int(sys.argv[2]); S=[int(x) for x in open(sys.argv[3])]
def co(i):
    if i<p*p: return (i//p,i%p,1)
    if i<p*p+p: return (i-p*p,1,0)
    return (1,0,0)
pts=[co(i) for i in S]
lines=[co(i) for i in range(p*p+p+1)]
import numpy as np
P=np.array(pts); Lm=np.array(lines)
cnt=((Lm@P.T)%p==0).sum(1)
print("size",len(S),"min",cnt.min(),"max",cnt.max(), "OK" if cnt.min()>=1 and cnt.max()<=C else "FAIL")
