# writes incidence: N, line index table, point-on-line table, frame indices
import sys,struct
IRR={4:(2,[1,1,1]),8:(2,[1,1,0,1]),16:(2,[1,1,0,0,1]),9:(3,[2,2,1]),25:(5,[2,4,1]),27:(3,[1,2,0,1])}
q=int(sys.argv[1])
if q in IRR: p,mod=IRR[q]
else: p,mod=q,[0,1]
h=len(mod)-1
def vec(a): return [(a//p**i)%p for i in range(h)]
def num(v): return sum(c*p**i for i,c in enumerate(v))
def mul(a,b):
    A,B=vec(a),vec(b);C=[0]*(2*h)
    for i in range(h):
        for j in range(h): C[i+j]+=A[i]*B[j]
    for d in range(2*h-1,h-1,-1):
        c=C[d]%p
        for i in range(h+1): C[d-h+i]-=c*mod[i]
    return num([x%p for x in C[:h]])
M=[[mul(a,b) for b in range(q)] for a in range(q)]
for a in range(1,q): assert sorted(M[a])==list(range(q)), "not field"
Ad=[[num([(x+y)%p for x,y in zip(vec(a),vec(b))]) for b in range(q)] for a in range(q)]
P=[(x,y,1) for x in range(q) for y in range(q)]+[(x,1,0) for x in range(q)]+[(1,0,0)]
N=len(P)
L=[[i for i,v in enumerate(P) if Ad[Ad[M[u[0]][v[0]]][M[u[1]][v[1]]]][M[u[2]][v[2]]]==0] for u in P]
idx={v:i for i,v in enumerate(P)}
on=bytearray(N*N)
for j,l in enumerate(L):
    for i in l: on[j*N+i]=1
lt=[0]*(N*N)
for j,l in enumerate(L):
    for a in l:
        for b in l: lt[a*N+b]=j
fr=[idx[(1,0,0)],idx[(1,1,0)],idx[(0,0,1)],idx[(1,1,1)]] if True else None
# frame: (1,0,0),(0,1,0)->normalized (0,1,0) is (x,1,0) with x=0
fr=[idx[(1,0,0)],idx[(0,1,0)],idx[(0,0,1)],idx[(1,1,1)]]
with open('inc%d.bin'%q,'wb') as f:
    f.write(struct.pack('ii',q,N)); f.write(struct.pack('4i',*fr)); f.write(struct.pack('%di'%(N*N),*lt)); f.write(bytes(on))
