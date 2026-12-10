import numpy as np, sys, time
from orbits import solve
from singer import singer
q=int(sys.argv[1]); Q=q*q
N,D=singer(Q)
for m in [q*q-q+1]:
    n=N//m
    nu=np.bincount(D%n,minlength=n)
    for C in range(3,16):
        t=time.time(); st,K=solve(nu,C,tl=120)
        print(f"q={q} Q={Q} m={m} n={n} C={C}: {st} ({time.time()-t:.1f}s)",flush=True)
        if st=='feas':
            loads=np.array([nu[(K-t)%n].sum() for t in range(n)])
            print("   K=",K.tolist(),"loadhist",np.bincount(loads).tolist(),flush=True); break
