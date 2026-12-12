import sys; sys.path.insert(0,'.')
from lemmas import *
sets=load_all(); G=PG(9)
for S in sorted(sets[9],key=len):
    o,c=evaluate(G,list(S))
    fails={k:v for k,v in o.items() if v.startswith('FAILS')}
    print(len(S),dict(sorted(c.t.items())),'(1,4)' if o['is (1,4)-set']=='yes' else '', fails)
