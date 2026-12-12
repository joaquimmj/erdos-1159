import math
def mx(p):
    sq=[0]*p
    for y in range(p): sq[y*y%p]+=1
    best=0
    for a in range(p):
        for b in range(p):
            if (4*a**3+27*b*b)%p==0: continue
            n=1+sum(sq[(x**3+a*x+b)%p] for x in range(p))
            best=max(best,n)
    return best
res={23:32,29:37,31:38,37:43,41:45,43:47,47:50,53:53,59:57,61:58}
for p,s in res.items():
    m=mx(p); print(p,"search C3",s,"maxEC",m,"hasse",int(p+1+2*math.sqrt(p)), "below" if s<m else "above/eq")
for p,s in {23:50,29:58,31:61,37:69,41:74,43:77,47:81,53:87,59:95,61:96}.items():
    print(p,"C4",s,"2p+2",2*p+2)
