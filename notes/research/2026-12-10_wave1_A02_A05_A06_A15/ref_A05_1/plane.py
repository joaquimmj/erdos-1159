import itertools, math
def gf(q):
    # returns add, mul tables for GF(q), q prime or 4,8,16
    polys={4:0b111,8:0b1011,16:0b10011}
    if q in polys:
        m=polys[q]; n=q.bit_length()-1
        def mul(a,b):
            r=0
            while b:
                if b&1: r^=a
                b>>=1; a<<=1
                if a>>n &1: a^=m
            return r
        A=[[a^b for b in range(q)] for a in range(q)]
        M=[[mul(a,b) for b in range(q)] for a in range(q)]
    else:
        A=[[(a+b)%q for b in range(q)] for a in range(q)]
        M=[[(a*b)%q for b in range(q)] for a in range(q)]
    return A,M
def pg(q):
    A,M=gf(q)
    pts=[(x,y,1) for x in range(q) for y in range(q)]+[(x,1,0) for x in range(q)]+[(1,0,0)]
    lines=[]
    for l in pts:
        lines.append([i for i,P in enumerate(pts) if A[A[M[P[0]][l[0]]][M[P[1]][l[1]]]][M[P[2]][l[2]]]==0])
    return pts,lines
def analyze(q,lines,S):
    S=set(S); N=len(lines); s=len(S)
    load=[len(S.intersection(l)) for l in lines]
    t=[load.count(i) for i in range(q+2)]
    ptl=[[] for _ in range(N)]
    for j,l in enumerate(lines):
        for P in l: ptl[P].append(j)
    W=[sum({2:1,3:2}.get(load[j],0) for j in ptl[P]) for P in range(N)]
    return load,t,ptl,W
