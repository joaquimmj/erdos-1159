import sys, json; sys.path.insert(0,'.')
from rlp import *
QS=set(int(x) for x in sys.argv[2].split(','))
cache={}; n=bad=0; seen={}
for line in open(sys.argv[1]):
    d=json.loads(line); q,s=d['q'],d['s']
    if q not in QS: continue
    if d['farkas']=='noprofile': print('noprofile',q,s); continue
    y=[Fr(v) for v in d['farkas']]
    if 't' in d:
        t=tuple(d['t']); assert t in tvecs(q,s), ('bad t',q,s,t)
        lab,R,B,cols=build(q,s,t,True); seen.setdefault((q,s),set()).add(t)
    else:
        lab,R,B,cols=build(q,s)
    assert len(y)==len(R)
    ok=farkas_ok(R,B,y); n+=1; bad+=not ok
    if not ok: print('FAIL',q,s,d.get('t'))
print('checked',n,'failed',bad)
if seen:
    for (q,s),ts in sorted(seen.items()):
        full=set(tvecs(q,s))
        print(q,s,'certified t',len(ts),'of',len(full), 'MISSING' if ts!=full else '')
