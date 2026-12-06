"""Level-1 size measurement for compute/l2box2526 (no certificate is kept): runs l2bbC4.py (T4BOX=1, lemma-free) for one
item and TMAX and stops it as soon as the level-1 line 'N integer x' is printed, or after L1 seconds (TIMEOUT, with the
last progress count), or on the generator's own MAXX abort.  usage: measure.py k-s-t4 TMAX   env: PY, L1 (240), MAXX
(400000).  Prints one line: L1 <item> TMAX=<n> box=<root bound> <x=N|MAXX>N|TIMEOUT>L1s x>=N> <seconds>s"""
import sys, os, subprocess, time, re
it, tm = sys.argv[1], sys.argv[2]; k, s, t4 = map(int, it.split('-'))
D = os.path.dirname(os.path.abspath(__file__)); PY = os.environ.get('PY', sys.executable)
L1 = int(os.environ.get('L1', 240)); MAXX = os.environ.get('MAXX', '400000')
env = dict(os.environ, P='13', TMAX=tm, T4BOX='1', PROG='500'); env.pop('LEMMAS', None)
sys.path.insert(0, D); os.environ['TMAX'] = tm
import l2bbC4 as G
t, T, R, rhs, g = G.setup(k, s, t4); (ib, cb), = G.CUBE.items(); box = (int(tm) * t[ib-1]) // cb[ib-1]
t0 = time.time()
pr = subprocess.Popen([PY, '-u', f'{D}/l2bbC4.py', str(k), str(s), str(t4), os.devnull, MAXX], stdout=subprocess.PIPE,
                      stderr=subprocess.STDOUT, text=True, env=env)
last, res = '', None
import threading, queue
Q = queue.Queue(); threading.Thread(target=lambda: [Q.put(l) for l in pr.stdout] + [Q.put(None)], daemon=True).start()
while res is None:
    try: ln = Q.get(timeout=max(0.1, L1 - (time.time() - t0)))
    except queue.Empty: res = f'TIMEOUT>{L1}s x>={last}'; break
    if ln is None: res = f'ERROR rc={pr.wait()}'; break
    m = re.search(r'nodes, (\d+) x,', ln)
    if m: last = m.group(1)
    m = re.search(r', (\d+) integer x', ln)
    if m: res = f'x={m.group(1)}'
    elif 'abort' in ln: res = f'MAXX>{MAXX}'
    elif time.time() - t0 > L1: res = f'TIMEOUT>{L1}s x>={last}'
pr.kill(); pr.wait()
print(f'L1 {it} TMAX={tm} t={tuple(t)} cube={cb}@{ib}-secant box={box} {res} {time.time()-t0:.0f}s', flush=True)
