import random,sys,subprocess
from analyze import *
p=31; seed=[tuple(map(int,l.split())) for l in open('seed31.txt')]
allpts=[(x,y,1) for x in range(p) for y in range(p)]+[(x,1,0) for x in range(p)]+[(1,0,0)]
S=set(seed)
for k in [4,8,12,16,20,24]:
  res=[]
  for t in range(4):
    rnd=random.Random(100*k+t)
    keep=rnd.sample(seed,len(seed)-k); rest=[P for P in allpts if P not in S]
    new=keep+rnd.sample(rest,k)
    open('pt.txt','w').write('\n'.join('%d %d %d'%P for P in new))
    out=subprocess.run(['./sts_anneal','31','32','20000000',str(t+1),'0.02','0.001','1','4','pt.txt'],capture_output=True,text=True).stdout.split('\n')
    R=[tuple(map(int,l.split())) for l in out[1:] if l.strip()]
    ov=len(set(R)&S)
    res.append((out[0].split('best=')[1], ov))
  print('k',k,res,flush=True)
