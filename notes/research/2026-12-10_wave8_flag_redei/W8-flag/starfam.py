import sys, time, json
sys.setrecursionlimit(100000)
from flag import Flag, tvec
from star import add_stars
r=int(sys.argv[1]); q=3*r+1; s=2*q+3; t=tvec(q,s,0)
A=(r-2,4,0,2*r); B=(r,1,0,2*r+1)
F=Flag(q,s,t)
t0=time.time()
S_st,O_st=add_stars(F,{A:4*r+1,B:2*r+4})
print('r',r,'S-stars',{a:len(v) for a,v in S_st.items() if v},'O-stars',sum(len(v) for v in O_st.values()),'size',F.size(),round(time.time()-t0,1),flush=True)
st,sol=F.solve(True,float(sys.argv[2]))
print('star layer:',st,round(time.time()-t0,1),flush=True)
if sol:
    print('exact check violations:',F.check(sol)[:3])
    json.dump({str(k):v for k,v in sol.items()},open(f'starfam_r{r}.json','w'))
    for k,v in sorted(sol.items(),key=str):
        if k[0] in ('x','z','w'): print(k,v)
