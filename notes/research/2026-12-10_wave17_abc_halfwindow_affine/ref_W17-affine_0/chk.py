import sys,re
def loads(p,S):
    S=set((i//p,i%p) for i in S)
    L=[]
    for m in range(p):
        for b in range(p): L.append(sum((x,(m*x+b)%p) in S for x in range(p)))
    for c in range(p): L.append(sum((c,y) in S for y in range(p)))
    return min(L),max(L),len(S)
for p,S in [(5,[0,1,5,14,15,20,21,22,23]),(5,[0,2,3,4,5,8,11,15,20]),(7,[0,7,8,9,13,16,19,23,24,25,29,35,42]),(7,[0,1,2,6,7,9,11,12,15,16,17,18,22,29,35,42]),(2,[0,1,2]),(3,list(range(9)))]:
    print(p,loads(p,S))
import glob
for f in sorted(glob.glob('../W17-affine/wit/ag*_c*.txt')):
    t=open(f).read(); p=int(re.search(r'ag(\d+)',f).group(1))
    nums=[int(x) for x in re.findall(r'\d+',t.split('S=')[-1])] if 'S=' in t else None
    print(f, t[:100].replace('\n',' | '))
    if nums: print(' ->',loads(p,nums))
