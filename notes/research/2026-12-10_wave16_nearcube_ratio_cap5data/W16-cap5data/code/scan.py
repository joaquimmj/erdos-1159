import sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
from pg import *
primes=[11,13,17,19,23,29,31,37,41,43,47]
files=subprocess.run("find /home/user/erdos-1159 -name '*.txt' -size -40k",shell=True,capture_output=True,text=True).stdout.split()
found=[]
for f in files:
    rows=[]
    try:
        for line in open(f):
            s=line.split('#')[0].split()
            if len(s)==3 and all(x.lstrip('-').isdigit() for x in s): rows.append([int(x) for x in s])
    except: continue
    if len(rows)<10: continue
    mx=max(max(r) for r in rows)
    for p in primes:
        if p<=mx: continue
        if len(rows)>4*p: continue
        try: S={norm(r,p) for r in rows}
        except: continue
        if len(S)!=len(rows): continue
        L,_=loads(S,p)
        if L.min()>=1 and L.max()<=5:
            found.append((p,len(S),f)); print(p,len(S),int(L.max()),f,flush=True)
