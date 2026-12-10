import json,sys
from collections import defaultdict
rows=[json.loads(l) for f in sys.argv[1:] for l in open(f)]
T=defaultdict(lambda:[0,0,0])
for r in rows:
    k=(r['q'],r['tag'],r['maxload'],r['s'], 's<2p' if r['s']<2*r['q'] else 's>=2p')
    T[k][0]+=1; T[k][1]+=r['pclosed']; T[k][2]+= (r.get('log_null_Fp',0)>0)
for k in sorted(T): print(k, "n=%d pclosed=%d logFI=%d"%tuple(T[k]))
