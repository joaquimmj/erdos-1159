import sys, json, ast, time
from flag import Flag, tvec
from star import add_stars
q,s,t3=map(int,sys.argv[1:4]); fn=sys.argv[4]
W={ast.literal_eval(k):v for k,v in json.load(open(fn)).items()}
t=tvec(q,s,t3); F=Flag(q,s,t)
x={a:W.get(('x',a),0) for a in F.Pin}
print('x',{a:v for a,v in x.items() if v})
t0=time.time()
S_st,O_st=add_stars(F,x)
print('S-stars',{a:len(v) for a,v in S_st.items() if x.get(a)},'O-stars',sum(len(v) for v in O_st.values()),'size',F.size(),round(time.time()-t0,1),flush=True)
st,sol=F.solve(True,float(sys.argv[5]) if len(sys.argv)>5 else 300)
print('star layer:',st, round(time.time()-t0,1))
if sol: json.dump({str(k):v for k,v in sol.items()},open(fn.replace('qwit','swit'),'w'))
