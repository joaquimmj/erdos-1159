# independent checker (prime p only): S = list of indices x*p+y. Loads computed by direct equation tests.
import sys
def loads(p,S):
    P=[(i//p,i%p) for i in S]; assert len(set(S))==len(S) and all(0<=i<p*p for i in S)
    out=[]
    for m in range(p):
        for t in range(p): out.append(sum(1 for x,y in P if (y-m*x-t)%p==0))
    for c in range(p): out.append(sum(1 for x,y in P if x==c))
    return out
if __name__=="__main__":
    for f in sys.argv[1:]:
        txt=open(f).read(); p=int(txt.split('p=')[1].split()[0])
        S=[int(v) for v in txt.split('S=')[1].split()]
        L=loads(p,S); print(f,'p',p,'|S|',len(S),'min load',min(L),'max load',max(L),'#lines',len(L))
