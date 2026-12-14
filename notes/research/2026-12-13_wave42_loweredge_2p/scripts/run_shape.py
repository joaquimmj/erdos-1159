import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shape import analyse, from_homog
W = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '2026-12-10_wave16_nearcube_ratio_cap5data', 'W16-cap5data', 'wit')
for name, p in [('PG2_13_cap5_s21_1.txt', 13), ('PG2_19_cap5_s33_1.txt', 19), ('PG2_17_cap5_s33_1.txt', 17), ('PG2_37_cap5_s77_1.txt', 37)]:
    analyse(p, 5, from_homog(os.path.join(W, name), p), name)
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
for name in ['ls_p17_C6_s34.txt', 'ls_p19_C6_s38.txt', 'ls_p29_C8_s65.txt']:
    p = int(name.split('_p')[1].split('_')[0]); C = int(name.split('_C')[1].split('_')[0])
    analyse(p, C, set(int(x) for x in open(os.path.join(D, name)).read().split()), name)
