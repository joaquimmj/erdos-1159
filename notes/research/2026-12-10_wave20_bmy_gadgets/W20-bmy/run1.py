import json,sys
from tool import *
base='scratch/atk/'
files=[('A03/cap4_p5.json',5),('W4-steiner/cap4_p5_my.json',5),('A03/cap4_p7.json',7),('W4-steiner/cap4_p7_my.json',7),('W2-pclosed-test/A11_cap4_p11.json',11)]
seen=set()
for f,p in files:
    for S in json.load(open(base+f)):
        key=(p,tuple(sorted(S)))
        if key in seen: continue
        seen.add(key)
        ld,t=profile(p,S); n=len(S)
        ne,rA,rAb,ok=lift_test(p,S)
        print(f"p={p} n={n} min/max load {ld.min()}/{ld.max()} t2={t[2]} t3={t[3]} t4={t[4]} defect={t[2]+.75*t[3]-n:+.2f} eqs={ne} rankA={rA} (<=2n-8={2*n-8}) obstr_dim={rAb-rA} lift={'YES' if ok else 'no'}")
