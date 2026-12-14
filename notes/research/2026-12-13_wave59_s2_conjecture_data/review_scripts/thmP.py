import sys
p=int(sys.argv[1]); e=int(sys.argv[2])
aff=[(x,pow(x,e,p)) for x in range(p)]
inv=lambda x:pow(x,p-2,p)
def loads(m):
    pr=[a for a,b in aff] if m=='v' else [(b-m*a)%p for a,b in aff]
    return [pr.count(c) for c in range(p)]
dirs=list(range(p))+['v']
D=[m for m in dirs if len(set(loads(m)))==1]
J=min(len(D),p-1)
def interp_deg(vals):
    # coefficient a_t = -sum_c g(c) c^{p-1-t} for t>=1 ; a_0 = g(0)
    a=[0]*p
    for t in range(1,p): a[t]=(-sum(vals[c]*pow(c,p-1-t,p) for c in range(p)))%p
    a[0]=vals[0]%p
    for t in range(p-1,-1,-1):
        if a[t]: return t
    return -1
mx=max(interp_deg(loads(m)) for m in dirs)
print("p",p,"e",e,"|D|",len(D),"J",J,"max deg load poly",mx,"bound p-1-J",p-1-J, "OK" if mx<=p-1-J else "VIOLATION")
