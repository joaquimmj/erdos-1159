"""A1 characteristic filter: evaluate the Ball-on-U row |U| >= min((t+1/2)(q+1),(t+1)q), t = ceil((s-q-1)/3),
on cap-4 sets at q = 9, 27 (where Ball's prime theorem is not available) and on prime witnesses (sanity).
Writes ../data/a1_charfilter.json."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common
import numpy as np

rows = []
for lab, q, S in common.witnesses(maxper=1):
    x = common.loads(q, S)
    if x.max() > 4:
        continue
    s = len(S); T = s - q - 1; t = -(-T // 3)
    U = int((x >= 2).sum()); B = min((t + 0.5) * (q + 1), (t + 1) * q)
    D = int(((x == 2) | (x == 3)).sum())
    rows.append(dict(label=lab, q=q, s=s, t=t, U=U, ball=B, margin=U - B, D=D))
    print(rows[-1])
json.dump(rows, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'a1_charfilter.json'), 'w'), indent=1)
