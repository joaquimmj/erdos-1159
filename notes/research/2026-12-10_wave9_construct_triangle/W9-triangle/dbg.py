from hist import *
x={(4,3,0,5):6,(5,1,1,5):12,(6,0,0,6):1}
z={(5,7,0,0):3,(8,2,1,1):24,(9,0,2,1):6,(9,1,0,2):81}
F,H=build(11,19,4,x,z,star=False,pairs=False)
import ast
wit={ast.literal_eval(k):v for k,v in json.load(open('/home/user/erdos-1159/notes/research/2026-12-10_wave8_flag_redei/W8-flag/wit_q11_s19_t4.json')).items()}
for k,v in wit.items():
    if k[0]=='w':
        i,M=k[1],k[2]; print(i,[ 'ABC'[[(4,3,0,5),(5,1,1,5),(6,0,0,6)].index(a)] for a in M], v, 'hist', [dict(c) for c,_ in H[i,M]])
st,sol,tm=cpsolve(F); print(st)
F2,H2=build(11,19,4,x,z,star=False,pairs=False,perline=False); print(cpsolve(F2)[0])
F2,H2=build(11,19,4,x,z,star=True,pairs=False,perline=False); print(cpsolve(F2)[0])
