import sys, numpy as np, pickle, os
from singer import singer
from collections import Counter
def getD(Q):
    fn=f"D_{Q}.pkl"
    if os.path.exists(fn): return pickle.load(open(fn,'rb'))
    r=singer(Q); pickle.dump(r,open(fn,'wb')); return r
def isdiffset(D,n):
    c=Counter((a-b)%n for a in D for b in D if a!=b); return len(c)==n-1 and set(c.values())=={1}
if __name__=="__main__":
    q=int(sys.argv[1]); Q=q*q; N,D=getD(Q)
    assert isdiffset(D,N)
    n1=q*q+q+1; n2=q*q-q+1
    m=np.zeros(n1,int)
    for d in D: m[d%n1]+=1
    print("q",q,"dist",Counter(m.tolist()))
    one=[r for r in range(n1) if m[r]==1]
    print("m=1 set is diffset of PG(2,q):",isdiffset(one,n1))
    # projection mod n2 (Baer)
    m2=np.zeros(n2,int)
    for d in D: m2[d%n2]+=1
    print("Baer proj dist",Counter(m2.tolist()))
    E=[r for r in range(n1) if m[r]==0]
    print("E size",len(E))
    pickle.dump((m,one,E),open(f"m_{q}.pkl","wb"))
