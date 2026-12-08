"""Screening (not evidence): for case (k,s) and U, for each t4 where level-1 LP with k-types in U is feasible, run
l2bbK with SCREEN=1 FIRSTSURV=1; stop at the first level-2 survivor. usage: python3 screen.py k s U"""
import sys, os, subprocess
from explore1 import lpfeas, I
k, s, U = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
Us = {tuple(int(a) for a in w.split(',')) for w in U.split(';')}
for t in [t for t in I.tvecs(s) if 4*t[3] <= k*s]:
    if not lpfeas(s, t, k, Us): continue
    env = dict(os.environ, P='13', KTYPES=U, SCREEN='1', FIRSTSURV='1')
    try:
        r = subprocess.run([sys.executable, 'l2bbK.py', str(k), str(s), str(t[3]), f'out/scr_{k}_{s}_{t[3]}.json', '2000000'], capture_output=True, text=True, env=env, timeout=1200)
        last = r.stdout.strip().splitlines()[-1]
    except subprocess.TimeoutExpired: last = 'TIMEOUT'
    print(f'{k}-{s} U={U} t4={t[3]}: {last[:120]}', flush=True)
    if 'LP-feasible (survivors)' in last and not last.split('LP-feasible')[0].rstrip().endswith(' 0'): break
