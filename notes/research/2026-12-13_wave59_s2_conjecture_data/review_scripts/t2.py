import json
from own_cp import solve
r=solve(7,[49,0],2,units=(7,8),T=300,seed=3); print(json.dumps(r),flush=True)
r=solve(7,[49,0,56],2,units=(8,),T=150,seed=3); print(json.dumps(r),flush=True)
