import json,glob
from plane import *; from check import check
for fn in sorted(glob.glob('/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/data/best_sets/*.json')):
    d=json.load(open(fn)); q=d['p']; pts,lines=pg(q)
    load=[len(set(d['points']).intersection(l)) for l in lines]
    print(fn.split('/')[-1], 'cap',d['cap'], 'maxload',max(load),min(load), len(d['points']))
    if max(load)<=4 and min(load)>=1: print(check(q,lines,d['points']))
