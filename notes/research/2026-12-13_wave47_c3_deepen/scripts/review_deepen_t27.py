from review_deepen_lem import *
q,A,M,pts,idx,INC=plane(3,[2,1,0])   # x^3 = 1 + 2x  (x^3 - 2x - 1 = x^3+x+2? check irreducible below)
# irreducibility: no root of x^3 - 2x - 1 in F3
assert all((t**3-t-2)%3 for t in range(3))
N=len(pts); INC=INC.astype(np.int64); print('N',N,'symmetric',(INC==INC.T).all())
rC=rank3(INC); print('q=27 rank C',rC)
rng=np.random.default_rng(1)
for trial in range(4):
    s=int(rng.integers(20,300)); S=rng.choice(N,s,replace=False)
    x=INC[:,S].sum(1); v=(1-x)%3
    inC=rank3(np.vstack([INC,v]))==rC
    pen=set(((INC.T@v)%3).tolist())
    print('random S size',s,'v in C*',inC,'pencil sums',pen,'(1-s)%3',(1-s)%3)
