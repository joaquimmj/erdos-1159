import json,time
from controls import satcap,check
t=time.time(); S=satcap(16); print('q16',len(S),check(16,S),time.time()-t,flush=True)
d=json.load(open('controls.json')); d['16']=S; json.dump(d,open('controls.json','w'))
