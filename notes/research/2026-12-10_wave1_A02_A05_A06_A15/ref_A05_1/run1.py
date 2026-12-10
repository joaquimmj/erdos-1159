import sys,json,glob
sys.path.insert(0,'.')
from chk import *
R='/home/user/erdos-1159/results/'
for fn,p in [("q7_cap4.txt",7),("q11_cap4.txt",11),("q13_cap5.txt",13),("q13_cap5_illes_pisinger24.txt",13),("q17_cap5.txt",17),("q19_cap5.txt",19)]:
    M=inc(p); S=set()
    for line in open(R+fn):
        line=line.strip()
        if not line or line.startswith('#'): continue
        S.add(idx(line.split()[:3],p))
    print(analyze(S,p,M,fn))
for f in sorted(glob.glob('/home/user/erdos-1159/docs/dossier/erdos1159_dossier_2026-12-09/data/best_sets/*.json')):
    d=json.load(open(f)); p=d['p']; M=inc(p)
    print(analyze(set(d['points']),p,M,f.split('/')[-1]))
