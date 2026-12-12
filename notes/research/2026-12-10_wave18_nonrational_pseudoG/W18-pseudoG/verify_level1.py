import json,sys
from core import *
from pipeline import E_y_from_weights, full_check
fn=sys.argv[1]; p=int(sys.argv[2])
sol=json.load(open(fn))
Wa={(int(k.split(',')[0]),int(k.split(',')[1]),1):v for k,v in sol.items() if v}
Wa[(0,1,0)]=1
E,y=E_y_from_weights(Wa,p)
res=full_check(E,p,fn,truth=Wa)
print(res)
# explicit: does (iii) fail?  (iii) <=> exists 0/1 set with these loads <=> (by injectivity of Radon over Q) w itself 0/1.
print('weights outside {0,1}:',{k:v for k,v in Wa.items() if v not in (0,1)})
