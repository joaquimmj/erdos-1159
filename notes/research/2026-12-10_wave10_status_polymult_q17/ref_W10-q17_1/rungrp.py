import sys,json,os
os.environ['TOOLS']='scratch/tools'
sys.path.insert(0,'/home/user/erdos-1159/results/symmetric_q17_19_23')
import gsat
q=int(sys.argv[1]); fin=sys.argv[2]; T=float(sys.argv[3])
for i,l in enumerate(open(fin)):
    d=json.loads(l)
    r=gsat.solve(q,4,[tuple(map(tuple,g)) for g in d['gens']],T,tag=f"q{q}_{d['kind']}_{i}",outdir='gout')
    r['kind']=d['kind']; print(json.dumps(r),flush=True)
