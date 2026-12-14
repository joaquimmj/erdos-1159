import json,sys
W52='../../../../notes/research/2026-12-13_wave52_asymmetric_witnesses/'
def rd(f,p):
    return [tuple(int(t)%p for t in l.split()) for l in open(f) if l.strip() and not l.startswith('#')]
def norm(v,p):
    for i in range(3):
        if v[i]%p: iv=pow(v[i],p-2,p); return tuple((x*iv)%p for x in v)
mons=lambda d:[(a,b,d-a-b) for a in range(d,-1,-1) for b in range(d-a,-1,-1)]
def ev(c,x,p,d): return sum(ci*pow(x[0],a,p)*pow(x[1],b,p)*pow(x[2],e,p) for ci,(a,b,e) in zip(c,mons(d)))%p
seed=set(norm(x,139) for x in rd('../../../../notes/research/2026-12-13_wave49_p103_partial_hesse/out/witnesses/p139_K8_G36.txt',139))
ref=[78, 0, 0, 0, 1, 0, 78, 0, 0, 78]
for l in open(W52+'out/stats.jsonl'):
    r=json.loads(l)
    if r['kind']!='A': continue
    p=r['p']; tag=r['tag'].split('|')[0]
    S=[norm(x,p) for x in rd(W52+'witnesses/'+tag+'.txt',p)]
    cc=r['conic']['desc']['coef']; c3=r['cubic']['desc']['coef']
    on2=[x for x in S if ev(cc,x,p,2)==0]; on3=[x for x in S if ev(c3,x,p,3)==0]
    extra=''
    if p==139:
        extra='seed-on-conic %d  A-on-conic-from-seed %d  inh %d (rep %s)'%(sum(1 for x in seed if ev(cc,x,p,2)==0),sum(1 for x in on2 if x in seed),sum(1 for x in S if ev(ref,x,p,3)==0),r['inherited'])
    print(tag,'conic',len(on2),'rep',r['conic']['m'],'cubic',len(on3),'rep',r['cubic']['m'],extra)
