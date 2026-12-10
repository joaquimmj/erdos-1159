import json,sys
sys.argv=['x','7','../A03/c4p7s13.json','0']
exec(open('mypg.py').read().split("p=int(sys.argv[1])")[0])
p=7; P,idx,Lines=build(p)
for f,i in [('../A03/c4p7s13.json',0),('../W2-pclosed-proof/g_p7_c5_s12.json',0)]:
    S=json.load(open(f))[i]; aff=affchart(S,p,P,Lines); G,K=GK(aff,p)
    v1={k:(-c)%p for k,c in K.items()}; v2=G
    d=max(i+j for (i,j) in list(v1)+list(v2)); e=(p-1)*(d-1)-3
    print(len(S),[ (ee,pg(v1,v2,p,ee)) for ee in range(e-4,e+5)])
