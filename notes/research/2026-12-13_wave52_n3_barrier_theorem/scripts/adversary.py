"""Falsifier for Conjecture N3: hill-climb / anneal over (a..C)-sets of PG(2,p) of fixed size s to MAXIMISE the
generic remainder Rgen (memo Thm 1) or N3 itself.  If max Rgen grew with p, N3 = O_C(1) would be false.
Points: affine (x, y, 1), (1, y, 0), (0, 1, 0).  A move = swap one point out, one point in, keeping all line loads
<= C (and >= 1 when BLOCK=1).  Annealing temperature on the objective.
usage: nice -n 19 python3 adversary.py OUT.jsonl p C s iters seed objective(Rgen|N3) [BLOCK]"""
import sys, json, time
import numpy as np
from engine import strata, dual_load, all_loads


def geometry(p):
    pts = [(x, y, 1) for x in range(p) for y in range(p)] + [(1, y, 0) for y in range(p)] + [(0, 1, 0)]
    lines = pts                                   # line [a:b:c] : a x + b y + c z = 0, same normalisation
    P = np.array(pts); L = np.array(lines)
    inc = (P @ L.T) % p == 0                      # N x N
    pl = [np.nonzero(inc[i])[0] for i in range(len(pts))]
    return pts, np.array(pl)


def main():
    out, p, C, s, iters, seed, obj = sys.argv[1], *map(int, sys.argv[2:7]), sys.argv[7]
    block = len(sys.argv) > 8 and sys.argv[8] == '1'
    rng = np.random.default_rng(seed)
    pts, pl = geometry(p)
    N = len(pts)
    # initial set: random greedy (0..C)-set of size s; if block, repair by adding/removing
    for _ in range(100):
        load = np.zeros(N, int); S = []
        for i in rng.permutation(N):
            if load[pl[i]].max() < C:
                S.append(i); load[pl[i]] += 1
                if len(S) == s:
                    break
        if len(S) == s:
            break
    inS = np.zeros(N, bool); inS[S] = True

    def score(idx):
        st = strata(dual_load([pts[i] for i in idx], p))
        pen = 0.0
        if block:
            pen = float((load == 0).sum())
        return (st[obj] - 0.05 * pen), st

    cur, st = score(np.nonzero(inS)[0])
    best = (cur, st, np.nonzero(inS)[0].tolist())
    T0 = 0.02
    t0 = time.time()
    for it in range(iters):
        T = T0 * (1 - it / iters) + 1e-4
        ins = np.nonzero(inS)[0]
        a = rng.choice(ins)
        load[pl[a]] -= 1
        cand = np.nonzero(~inS)[0]
        rng.shuffle(cand)
        b = None
        for c in cand[:200]:
            if c != a and load[pl[c]].max() < C:
                b = c; break
        if b is None:
            load[pl[a]] += 1; continue
        load[pl[b]] += 1; inS[a] = False; inS[b] = True
        new, nst = score(np.nonzero(inS)[0])
        if new >= cur or rng.random() < np.exp((new - cur) / T):
            cur, st = new, nst
            if cur > best[0] and (not block or (load == 0).sum() == 0):
                best = (cur, nst, np.nonzero(inS)[0].tolist())
        else:
            load[pl[b]] -= 1; load[pl[a]] += 1; inS[b] = False; inS[a] = True
    S = [pts[i] for i in best[2]]
    L = all_loads(S, p)
    rec = dict(p=p, C=C, s=s, iters=iters, seed=seed, obj=obj, block=block, loads=[int(L.min()), int(L.max())],
               sec=round(time.time() - t0), best=best[1], S=S)
    with open(out, 'a') as fo:
        fo.write(json.dumps(rec) + '\n')
    b = best[1]
    print(p, C, s, obj, 'block' if block else '', 'loads', L.min(), L.max(), 'N3=%.4f PhiE=%.4f PhiH=%.4f Rgen=%.4f'
          % (b['N3'], b['PhiE'], b['PhiH'], b['Rgen']), 'sec', rec['sec'], flush=True)


if __name__ == '__main__':
    main()
