"""Level-set criticality census on (1..C)-sets vs random sets of the same size (prime q and q = 9, 27)."""
import json, sys, time
import numpy as np
from plane import make_plane
from sets import baer, hermitian, two_graph, repo_witness
from levelsets import analyse, summarise

REPO = '../../2026-12-11_sweep_p41_151/witnesses/'
ls = json.load(open('../out/ls_sets.json'))
cases = []
planes = {}
def P(q):
    if q not in planes: planes[q] = make_plane(q)
    return planes[q]
for name, S in ls.items():
    q = int(name.split('_')[0][1:]); cases.append((name, q, S))
cases.append(('q9_baer', 9, baer(P(9))))
cases.append(('q9_hermitian', 9, hermitian(P(9))))
cases.append(('q27_twograph', 27, two_graph(P(27))))
cases.append(('p41_K5_repo', 41, repo_witness(P(41), REPO + 'p41_K5.txt')))
cases.append(('p59_K7_repo', 59, repo_witness(P(59), REPO + 'p59_K7.txt')))
rng = np.random.default_rng(1)
rows = []
for name, q, S in cases:
    Pl = P(q); t = time.time()
    ld = Pl.loads(S)
    pts = np.arange(Pl.n) if q <= 31 else rng.choice(Pl.n, 120, replace=False)
    r = summarise(analyse(Pl, S, pts), q)
    R = rng.choice(Pl.n, len(S), replace=False)
    rr = summarise(analyse(Pl, R, pts), q)
    row = dict(name=name, q=q, size=len(S), cap=int(ld.max()), minload=int(ld.min()), set=r, random=rr,
               secs=round(time.time() - t, 1))
    rows.append(row); print(json.dumps(row), flush=True)
json.dump(rows, open('../out/levelsets.json', 'w'), indent=1)
