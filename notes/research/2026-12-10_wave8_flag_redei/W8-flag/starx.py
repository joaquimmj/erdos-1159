import sys, json, ast, time
sys.setrecursionlimit(100000)
from flag import Flag, tvec
from star import add_stars
q,s,t3=map(int,sys.argv[1:4]); xs=json.load(open(sys.argv[4]))
for xd in xs:
    x={ast.literal_eval(k):v for k,v in xd.items() if v}
    F=Flag(q,s,tvec(q,s,t3)); t0=time.time()
    S_st,O_st=add_stars(F,x)
    st,sol=F.solve(True,float(sys.argv[5]) if len(sys.argv)>5 else 100)
    print('x',x,'S-stars',{a:len(v) for a,v in S_st.items() if a in x},'O-stars',sum(len(v) for v in O_st.values()),'star layer',st,round(time.time()-t0,1),flush=True)
    if sol: json.dump({str(k):v for k,v in sol.items()},open(f'starx_q{q}_s{s}_t{t3}.json','w'))
