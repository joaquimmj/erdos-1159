import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from plane import lines_of, loads, profile
for fn in sys.argv[1:]:
    q = int(fn.split('_p')[1].split('_')[0]); C = int(fn.split('_C')[1].split('_')[0])
    S = [int(x) for x in open(fn).read().split()]
    Ls = lines_of(q); ld = loads(S, Ls)
    print(os.path.basename(fn), 'size', len(S), '=2p%+d' % (len(S)-2*q), 'valid' if min(ld) >= 1 and max(ld) <= C else 'INVALID', profile(S, Ls))
