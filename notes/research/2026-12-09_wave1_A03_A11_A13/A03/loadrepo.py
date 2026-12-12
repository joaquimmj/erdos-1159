import json,sys
from pgp import *
def load(path,p):
    P,idx,Lines=build(p); S=[]
    for line in open(path):
        if line.startswith('#') or not line.strip(): continue
        v=[int(x)%p for x in line.split()[:3]]
        if v[2]: iz=pow(v[2],p-2,p); v=[v[0]*iz%p,v[1]*iz%p,1]
        elif v[1]: iy=pow(v[1],p-2,p); v=[v[0]*iy%p,1,0]
        else: v=[1,0,0]
        S.append(idx[tuple(v)])
    return sorted(set(S))
if __name__=="__main__":
    p=int(sys.argv[2]); json.dump([load(sys.argv[1],p)],open(sys.argv[3],'w'))
