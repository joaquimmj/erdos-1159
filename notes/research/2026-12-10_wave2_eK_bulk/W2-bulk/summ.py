import sys,subprocess,math,statistics as st
def run(p,piece,nmax,trials,mode,seed):
    out=subprocess.run(['./ru',str(p),str(piece),str(nmax),str(trials),str(mode),str(seed)],capture_output=True,text=True).stdout
    rows=[tuple(map(int,l.split())) for l in out.split('\n') if l]
    by={}
    for tr,n,e,mx,_ in rows: by.setdefault(tr,[]).append((n,e,mx))
    return by
for p in map(int,sys.argv[1].split(',')):
  N=p*p+p+1
  for piece,name in [(0,'conic'),(1,'cubic'),(2,'point')]:
    for mode in (0,1):
      by=run(p,piece,60,12,mode,7)
      res={}
      for M in (1, int(math.sqrt(p))):
        caps=[];ns=[]
        for tr,L in by.items():
          for n,e,mx in L:
            if e<M: caps.append(mx); ns.append(n); break
        res[M]=(st.median(caps) if caps else None, st.median(ns) if ns else None, len(caps))
      print(p,name,'mode',mode,' block(E=0): medcap,med_n,succ',res[1],'  bulk(E<sqrt p): ',res[int(math.sqrt(p))],flush=True)
