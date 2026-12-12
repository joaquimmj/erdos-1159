import json,sys
from geom import pg
D='/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/data/best_sets/'
for p in [11,17,19,29,31,37,53]:
    d=json.load(open(D+f'best_p{p}.json'))
    S=set(d['set'] if 'set' in d else d['points'])
    N,_,L=pg(p)
    loads=[len(S&set(l)) for l in L]
    tang={x:0 for x in S}
    for l,ld in zip(L,loads):
        if ld==1:
            for x in l:
                if x in S: tang[x]+=1
    # line linf ok iff every x in S∩linf has tangents only linf
    good=[]
    for i,l in enumerate(L):
        ok=all(tang[x]-(1 if loads[i]==1 else 0)==0 for x in S&set(l))
        if ok: good.append(i)
    print(p,'cap',max(loads),'|S|',len(S),'points with no tangent',sum(1 for x in S if tang[x]==0),'good linf',len(good))
