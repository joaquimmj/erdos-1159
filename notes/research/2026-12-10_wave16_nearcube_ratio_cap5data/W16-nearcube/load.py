import json,glob
from core import *
R='/home/user/erdos-1159/notes/research/'
def allsets():
    out={}
    for p in (5,7,11):
        L=[]
        for line in open(R+'2026-12-09_wave1_A03_A11_A13/A11/cap4_p%d.txt'%p):
            L.append(json.loads(line))
        for f in glob.glob(R+'2026-12-10_wave4_steiner/W4-steiner/cap4_p%d_my.json'%p)+glob.glob(R+'2026-12-10_wave2_pclosed/W2-pclosed-test/A11_cap4_p%d.json'%p):
            L+=json.load(open(f))
        good=[];seen=set()
        for S in L:
            S=sorted(set(S)); ld=loads(p,S)
            if min(ld)>=1 and max(ld)<=4 and tuple(S) not in seen:
                seen.add(tuple(S)); good.append(S)
        out[p]=good
    return out
if __name__=='__main__':
    A=allsets()
    for p in A: 
        from collections import Counter
        print(p,len(A[p]),Counter(len(S) for S in A[p]))
