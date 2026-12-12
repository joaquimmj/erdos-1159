import sys,json,time
from satcap import solve
p=int(sys.argv[1]); size=int(sys.argv[2]); n=int(sys.argv[3])
s,P,Lines,N=solve(p,4,size=size)
sols=[];t=time.time()
while len(sols)<n and s.solve():
    m=s.get_model(); S=[i for i in range(N) if m[i]>0]; sols.append(S); s.add_clause([-(i+1) for i in S])
    print(len(sols),time.time()-t,flush=True)
json.dump(sols,open(f"cap4_p{p}_s{size}.json","w"))
