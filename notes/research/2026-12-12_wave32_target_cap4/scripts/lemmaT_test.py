"""Evaluate (MODE extended: hypothesis 3f <= q-2 relaxed to f <= q-2, see memo Sec. 4) the conclusion (T2) of Lemma T (cube directions, paper/pg13 Sec. 4; proof divides by 3)
on stored cap-4 sets, including q = 9, 27 (char 3) where the proof does not apply.
For a line l with w = |l cap S| and s - w = q + 3f, 1 <= f, 3f <= q-2:
 cube direction = R in l minus S with every other line through R of load 1 or 4;
 F-lines of R = the 4-lines through R other than l.
(T2): an affine point lies on <= f F-lines, or on an F-line of every cube direction (centre);
      if there are > f cube directions, there are <= f centres."""
import json, os, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else 'extended'   # 'paper': 3f <= q-2; 'extended': f <= q-2
from gf import PG
from lemma_test import load_coord, DATA

def testT(G, S, tag):
    q = G.q; s = len(S); Ss = set(S); ld = G.loads(S)
    res = dict(tag=tag, q=q, s=s, lines=0, maxcube=0, viol_count=0, viol_centres=0, max_over=0, viol_ncube=0, worst_ncube=None)
    for j, l in enumerate(G.L):
        w = ld[j]; r = s - w - q
        if r < 3 or r % 3: continue
        f = r // 3
        if f > q-2 or (MODE == 'paper' and r > q-2): continue
        cubes = []
        for R in l:
            if R in Ss: continue
            if all(ld[jj] in (1, 4) for jj in G.ptlines[R] if jj != j):
                cubes.append([jj for jj in G.ptlines[R] if jj != j and ld[jj] == 4])
        res['lines'] += 1; res['maxcube'] = max(res['maxcube'], len(cubes))
        if 3*len(cubes) > q + 2*f:   # Corollary T*: n_cube <= (q+2f)/3
            res['viol_ncube'] += 1; res['worst_ncube'] = (w, f, len(cubes), (q+2*f)/3)
        if not cubes: continue
        cnt = {}
        for Fl in cubes:
            for jj in Fl:
                for Q in G.L[jj]:
                    if Q not in G.Lset[j]: cnt[Q] = cnt.get(Q, 0) + 1
        nc = len(cubes)
        centres = [Q for Q, c in cnt.items() if c == nc]
        for Q, c in cnt.items():
            if f < c < nc: res['viol_count'] += 1
            res['max_over'] = max(res['max_over'], c - f if c < nc else 0)
        if nc > f and len(centres) > f: res['viol_centres'] += 1
    return res

if __name__ == '__main__':
    for q, files in ((7, ['q7_cap4.txt', 'q7_cap4_k5_s17.txt', 'q7_cap4_k6_s19.txt', 'q7_cap4_k6_s20.txt']), (11, ['q11_cap4.txt'])):
        G = PG(q)
        for f in files: print(json.dumps(testT(G, load_coord(G, os.path.join(DATA, f)), f)))
    for q in (8, 9, 16, 27):
        G = PG(q); seen = set()
        for i, S in enumerate(json.load(open(os.path.join(DATA, 'sets_q%d.json' % q)))):
            key = (len(S), tuple(sorted(G.loads(S))))
            if key in seen: continue
            seen.add(key); print(json.dumps(testT(G, S, 'sets_q%d[%d]' % (q, i))))
