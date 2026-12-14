"""Route-C logged data keyed like items.py / sample lines: (case, 'k s type M T B2 B3 t Z') -> (nodes, check_s)."""
import glob


def routec_rows():
    rows = {}
    for f in sorted(glob.glob('results/q13_*/xcc_*/job_*.txt')):
        for l in open(f):
            if not l.startswith('XITEM\t'): continue
            x = l.rstrip('\n').split('\t')
            if len(x) < 14 or x[7] != 'UNSAT': continue
            M, T, B2, B3 = (v or '-' for v in x[4].split(';'))
            k, s = x[1].split('-')
            rows[(x[1], ' '.join([k, s, x[3], M, T, B2, B3, x[5], x[6]]))] = (int(x[9]), float(x[13]))
    return rows
