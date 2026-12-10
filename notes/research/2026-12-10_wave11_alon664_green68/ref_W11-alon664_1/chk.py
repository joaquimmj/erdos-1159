import sys
sys.path.insert(0,'scratch/atk/W11-alon664/code')
import bounds
from math import log
q=1009
for C in [2,3,4]:
    k=bounds.min_k(q,C); print(C,k, bounds.kfold_logP(q,C,k), bounds.kfold_logP(q,C,k-1), flush=True)
