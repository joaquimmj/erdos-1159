import subprocess, sys, time, json, os
# usage: drive.py tag budget_sec  p:C:s0[:iters] ...
tag=sys.argv[1]; budget=float(sys.argv[2]); jobs=sys.argv[3:]
here=os.path.dirname(os.path.abspath(__file__))
out=open(os.path.join(here,f'drive_{tag}.log'),'a')
t0=time.time(); per=budget/len(jobs)
for j in jobs:
    f=j.split(':'); p,C,s=int(f[0]),int(f[1]),int(f[2]); it=int(f[3]) if len(f)>3 else 30000*p*p
    tj=time.time(); best=None; seed=1; fails=0
    while time.time()-tj<per and s>p:
        r=subprocess.run([os.path.join(here,'sa3'),str(p),str(C),str(s),str(it),str(seed),'1'],capture_output=True,text=True)
        seed+=1
        line=[l for l in r.stdout.splitlines() if l.startswith('SET')]
        if line:
            S=[int(x) for x in line[0].split()[1:]]; best=(s,S)
            json.dump({'p':p,'C':C,'points':S},open(os.path.join(here,'sets',f'p{p}_C{C}_s{s}.json'),'w'))
            print(f'p={p} C={C} s={s} FOUND t={time.time()-tj:.0f}',file=out,flush=True); s-=1; fails=0
        else:
            fails+=1
            cost=r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ''
            print(f'p={p} C={C} s={s} fail#{fails} {cost}',file=out,flush=True)
            if fails>=4: break
    print(f'RESULT p={p} C={C} best_s={best[0] if best else None}',file=out,flush=True)
