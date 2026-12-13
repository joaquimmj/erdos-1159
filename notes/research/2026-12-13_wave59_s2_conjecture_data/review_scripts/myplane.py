# independent GF(3^h) with given reduction poly (x^h = sum red[i] x^i), int encoding a = sum c_i 3^i
import itertools
def gf(h, red):
    q=3**h
    def vec(a): return [(a//3**i)%3 for i in range(h)]
    def enc(v): return sum(c*3**i for i,c in enumerate(v))
    add=[[enc([(x+y)%3 for x,y in zip(vec(a),vec(b))]) for b in range(q)] for a in range(q)]
    def pm(a,b):
        r=[0]*(2*h)
        for i,x in enumerate(vec(a)):
            for j,y in enumerate(vec(b)): r[i+j]=(r[i+j]+x*y)%3
        for k in range(2*h-1,h-1,-1):
            c=r[k]; r[k]=0
            for i,t in enumerate(red): r[k-h+i]=(r[k-h+i]+c*t)%3
        return enc(r[:h])
    mul=[[pm(a,b) for b in range(q)] for a in range(q)]
    return q,add,mul
def pg(q,add,mul):
    pts=[]
    for a in range(q):
        for b in range(q): pts.append((a,b,1))
    for a in range(q): pts.append((a,1,0))
    pts.append((1,0,0))
    idx={p:i for i,p in enumerate(pts)}
    def dot(u,v):
        s=0
        for x,y in zip(u,v): s=add[s][mul[x][y]]
        return s
    lines=[[i for i,p in enumerate(pts) if dot(L,p)==0] for L in pts]
    return pts,idx,lines,dot
