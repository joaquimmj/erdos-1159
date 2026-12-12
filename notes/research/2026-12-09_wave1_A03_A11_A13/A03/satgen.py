import sys,json,time
from satcap import solve
p=int(sys.argv[1]); C=int(sys.argv[2]); size=int(sys.argv[3]); n=int(sys.argv[4]); out=sys.argv[5]
s,P,Lines,N=solve(p,C,size=size)
sols=[]
while len(sols)<n and s.solve():
    m=s.get_model(); S=[i for i in range(N) if m[i]>0]; sols.append(S); s.add_clause([-(i+1) for i in S])
json.dump(sols,open(out,"w")); print(len(sols))
