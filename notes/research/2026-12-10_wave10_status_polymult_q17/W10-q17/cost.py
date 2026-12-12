# order-of-magnitude cost of the allt4q/xcc exhaustive split at q=17, from sampled level-2 sub-items
import re,statistics
from collections import defaultdict
nodes=defaultdict(list)
for l in open('sub_17.txt'):
    m=re.search(r'case=(\S+) .*ncol=2 .*rc=0 .*search-nodes=(\d+)',l)
    if m: nodes[m.group(1)].append(int(m.group(2)))
items={'9-30':750750,'10-31':15015,'8-33':101576475,'9-36':48498450,'10-37':11771760,'12-37':6370,'11-34':10920,'14-43':1050}
OVER=11.0      # Sum over 560^2 level-2 sub-items / actual item nodes, measured on 10-31 seed 1 (1.18e8 nodes)
RATE=1.5e5     # nodes per CPU-second end to end (search 4.5e5/s measured locally; LRAT checking assumed 2x search)
tot=0
for c,v in sorted(nodes.items(),key=lambda x:items[x[0]]):
    mu=statistics.mean(v); per=560**2*mu/OVER; h=items[c]*per/RATE/3600; tot+=h
    print(f'{c:6s} samples={len(v)} mean_lvl2_nodes={mu:,.0f} est_item_nodes={per:.2e} est_item_cpu_h={per/RATE/3600:.3g} items~{items[c]:,} case_cpu_h~{h:.2e}')
print(f'sum over these 8 of 30 cases: ~{tot:.1e} CPU-hours')
