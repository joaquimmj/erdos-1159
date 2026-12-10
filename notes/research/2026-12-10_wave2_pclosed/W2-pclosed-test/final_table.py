from cls2 import classes
from collections import defaultdict
import glob
files=['res_old.jsonl','r7.jsonl','r9.jsonl','r11.jsonl','r13.jsonl','m7.jsonl','m11.jsonl','m11n.jsonl','m11n21.jsonl','m13.jsonl','m13c.jsonl']
T=defaultdict(lambda:[0,0,0])
for q in (5,7,9,11,13):
    for r in classes(q,files):
        capc='cap4' if r['cap']<=4 else ('cap5' if r['cap']==5 else 'cap>=6')
        reg='d<=p-2' if r['d']<=q-2 else ('d=p-1' if r['d']==q-1 else 'd>=p')
        k=(q,capc,reg); T[k][0]+=1; T[k][1]+= (r['pclosed']==True); T[k][2]+=r['n']
print('q | cap | regime | #inequiv minimal sets (fingerprint classes) | #p-closed | #sets sampled')
for k in sorted(T): print(*k,'|',T[k][0],'|',T[k][1],'|',T[k][2])
