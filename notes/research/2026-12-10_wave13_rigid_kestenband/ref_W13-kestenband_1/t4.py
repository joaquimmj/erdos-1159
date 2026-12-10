import numpy as np, random, math
def run(q,s,trials,seed=1):
    rng=random.Random(seed)
    # points of PG(2,q) normalized
    pts=[(1,a,b) for a in range(q) for b in range(q)]+[(0,1,b) for b in range(q)]+[(0,0,1)]
    P=np.array(pts,dtype=np.int64)
    leg=np.array([0]+[1 if pow(x,(q-1)//2,q)==1 else -1 for x in range(1,q)])
    worst=1e9
    for t in range(trials):
        Ms=[]
        while len(Ms)<s:
            A=np.array([[rng.randrange(q) for _ in range(3)] for _ in range(3)]); A=(A+A.T)%q
            d=int(round(np.linalg.det(A)))%q
            # exact det mod q
            d=(A[0,0]*(A[1,1]*A[2,2]-A[1,2]*A[2,1])-A[0,1]*(A[1,0]*A[2,2]-A[1,2]*A[2,0])+A[0,2]*(A[1,0]*A[2,1]-A[1,1]*A[2,0]))%q
            if d: Ms.append((A,int(d)))
        Qv=[np.einsum('ni,ij,nj->n',P,A,P)%q for A,d in Ms]
        ext=np.ones(len(P),bool)
        for (A,d),v in zip(Ms,Qv): ext&= (v!=0)&(leg[(-d*v)%q]==1)
        Bs=2**-s*(q+1)-(s-2+2**(1-s))*math.sqrt(q)-s
        # lines: same normalized triples; inc via dot
        for L in pts:
            on=(P@np.array(L))%q==0
            idx=np.nonzero(on)[0]
            # binary forms on line: param by two basis points
            u,v=P[idx[0]],P[idx[1]]
            good=True; roots=[]
            for A,d in Ms:
                a=int(u@A@u)%q; b=int(u@A@v)%q; c=int(v@A@v)%q
                disc=(b*b-a*c)%q
                if disc==0: good=False;break
                roots.append((a,b,c))
            if not good: continue
            # pairwise common root: resultant of a x^2+2b x y + c y^2
            for i in range(s):
                for j in range(i+1,s):
                    a1,b1,c1=roots[i];a2,b2,c2=roots[j]
                    res=((a1*c2-a2*c1)**2-4*(a1*b2-a2*b1)*(b1*c2-b2*c1))%q
                    if res==0: good=False
            if not good: continue
            z=int(ext[idx].sum()); worst=min(worst,z-Bs)
    print(q,s,'min over good lines of Z-B_s =',round(worst,2),flush=True)
run(101,2,3); run(211,3,2); run(101,1,2)
