#!/usr/bin/env python3
"""Summary table of data/containers.jsonl: for each (q, C, fingerprint budget class), the number of
input sets S, how many are blocking, and how many of the containers X are blocking."""
import json, os, collections
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'containers.jsonl')
rows = [json.loads(l) for l in open(D) if l.strip() and not l.startswith('#')]
agg = collections.OrderedDict()
for r in rows:
    q = r['q']
    cls = 'q/2' if r['f'] == min(r['S'], -(-q // 2)) else ('q' if r['f'] == min(r['S'], q) else '|S|')
    if r['f'] == r['S']:
        cls = '|S|'
    key = (q, r['C'], r['set'][0] == 'W', cls)
    a = agg.setdefault(key, dict(n=0, Xblk=0, Xsz=[], Xfull=0, extra=[]))
    a['n'] += 1
    a['Xblk'] += r['X_blocking']
    a['Xsz'].append(r['X_over_q'])
    a['Xfull'] += r['X_full_lines'] > 0
    if r['extra'] is not None and r['set'][0] != 'W':
        a['extra'].append(r['extra'])
print('q  C  S-blocking  f    #S  #X-blocking  |X|/q range   #X with a full line  extra pts to block (non-blocking S)')
for (q, C, w, cls), a in agg.items():
    print('%-3d %-2d %-11s %-4s %-3d %-12d %5.2f-%-6.2f %-20d %s' % (q, C, 'yes' if w else 'no', cls, a['n'], a['Xblk'],
          min(a['Xsz']), max(a['Xsz']), a['Xfull'], sorted(a['extra'])))
