#!/usr/bin/env python3
"""Summarise out/interp_census.txt by family.  Usage: python3 census_summary.py ../out/interp_census.txt"""
import re, sys
rows = [l for l in open(sys.argv[1]) if 'q=' in l and 'signed' not in l]
def parse(l):
    a, b = l.split(' | ')
    d = dict(re.findall(r'(\w+)=(\d+)', a)); d['S'] = re.search(r'\|S\|=(\d+)', a).group(1)
    return l.split()[0], d, dict(re.findall(r'(\w+)=(\d+)', b))
cats = {'asymmetric (wave 52, trivial stabiliser)': lambda n: '_C' in n and '_f' in n,
        'F21-invariant (wave 50)': lambda n: 'F21' in n,
        'group-orbit / sweep (p41-p103 K, gl2, singer, octa, mm, G36)': lambda n: any(k in n for k in ['gl2', 'singer', 'octa', 'mm_', 'G36', '_K7.txt', '_K5.txt']),
        'barriers_note (p = 5, 23, 29)': lambda n: 'PG2_' in n,
        'char 3 (q = 9, 27)': lambda n: n.startswith('W19') or n.startswith('S2G')}
for c, f in cats.items():
    R = [parse(l) for l in rows if f(l.split()[0])]
    gap = [int(d['gen']) - int(d['D0']) for n, d, r in R]
    cw = [int(d['conic']) / int(d['S']) for n, d, r in R]
    low = sum(1 for (n, d, r) in R if int(d['conic']) < int(r['conic']))
    lowc = sum(1 for (n, d, r) in R if int(d['cubic']) < int(r['cubic']))
    print('%s: %d sets; gen - D0 = %s; random-control gen - D0 = %s; max conic fraction %.3f; '
          'best conic below random control in %d/%d, best cubic below in %d/%d'
          % (c, len(R), sorted(gap), sorted(int(d['gen']) - int(r['D0']) for n, d, r in R), max(cw), low, len(R), lowc, len(R)))
