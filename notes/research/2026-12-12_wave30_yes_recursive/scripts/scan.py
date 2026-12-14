"""For a family instance, find the smallest K for which delete+greedy repair
gives a blocking set with cap <= K (K scanned upward from Kmin), several repair seeds.

usage: python3 scan.py FAMILY p genseed nrepair Kmin [params...]
prints: FAMILY p params size0 cap0 unc0 | bestK size dels adds
"""
import sys, subprocess, os
here = os.path.dirname(os.path.abspath(__file__))
fam, p, gs, nrep, kmin = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
params = sys.argv[6:]
pts = subprocess.run(['python3', os.path.join(here, 'gen.py'), fam, str(p), str(gs)] + params,
                     capture_output=True, text=True).stdout.strip().split('\n')
body = '\n'.join(pts)

def run(K, seed):
    out = subprocess.run([os.path.join(here, 'repair')], input='%d %d %d %d\n%s\n' % (p, K, seed, len(pts), body),
                         capture_output=True, text=True).stdout
    return dict(kv.split('=', 1) for kv in out.split())

r0 = run(10 ** 6, 0)
best = None
K = kmin
while best is None and K <= 40:
    for s in range(1, nrep + 1):
        r = run(K, s)
        if r['ok'] == '1':
            best = (K, r); break
    K += 1
K, r = best if best else (None, {'size': '-', 'dels': '-', 'adds': '-'})
print('%s p=%d gs=%d params=%s size0=%s cap0=%s unc0=%s | Kbest=%s size=%s dels=%s adds=%s' % (
    fam, p, gs, ','.join(params), r0['size0'], r0['cap0'], r0['uncovered0'], K, r['size'], r['dels'], r['adds']))
sys.stdout.flush()
