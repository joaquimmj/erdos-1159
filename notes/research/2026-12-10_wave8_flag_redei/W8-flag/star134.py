import sys, time
sys.setrecursionlimit(100000)
from flag import Flag, tvec
from star import add_stars
r=int(sys.argv[1]); q=3*r+2; s=2*q-1; t=tvec(q,s,3*q-5)
C=(r+1,0,4,2*r-2); E=(r,0,7,2*r-4)
F=Flag(q,s,t); t0=time.time()
S_st,O_st=add_stars(F,{C:5*r+6,E:r-3})
print('r',r,'S-stars',{a:len(v) for a,v in S_st.items() if v},'O-stars',sum(len(v) for v in O_st.values()),'size',F.size(),flush=True)
st,sol=F.solve(True,float(sys.argv[2]))
print('star layer',st,round(time.time()-t0,1),'viol',F.check(sol)[:2] if sol else None)
