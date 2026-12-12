import sys, ast, glob, re, time
from hist import *
D='/home/user/erdos-1159/notes/research/2026-12-10_wave8_flag_redei/W8-flag/'
files=sys.argv[1:]
for f in files:
    q,s,t3=map(int,re.findall(r'q(\d+)_s(\d+)_t(\d+)',f)[0])
    w={ast.literal_eval(k):v for k,v in json.load(open(D+f)).items()}
    x={k[1]:v for k,v in w.items() if k[0]=='x' and v}; z={k[1]:v for k,v in w.items() if k[0]=='z' and v}
    t0=time.time()
    F,H=build(q,s,t3,x,z,star=False,pairs=False)
    st1,_,_=cpsolve(F,tl=300)
    st2='-'
    if st1!='INFEASIBLE':
        F,H=build(q,s,t3,x,z,star=False,pairs=True); st2,_,_=cpsolve(F,tl=300)
    print(f,'perline',st1,'pairs',st2,round(time.time()-t0,1),flush=True)
