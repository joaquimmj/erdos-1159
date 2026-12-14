"""Main run: N3 split (full / pencil / rest) for each witness, its group-matched null (lsinv ls solutions of the
same orbit instance, random seeds; for kr:3 also other K_r classes) and an unstructured greedy (0..C) null.
usage: nice -n 19 python3 run_main.py LSINV_DIR WORKDIR OUTJSONL p [p ...]
LSINV_DIR: a compiled copy of compute/lsinv (lsinv, orbinc built); WORKDIR: scratch for instances."""
import os, sys, json, time, subprocess
import numpy as np
LS, WORK, OUT = (sys.argv[1:4] if __name__ == "__main__" else (os.environ["LSINV"], os.environ["WORKDIR"], None))
sys.path.insert(0, LS)
import build_instance as BI
import groups
from gowers_engine import dual_load, n3_split
from identify_groups import read

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
SW = os.path.join(REPO, 'notes/research/2026-12-11_sweep_p41_151/witnesses')
KC = os.path.join(REPO, 'notes/research/2026-12-12_wave24_kcensus/witnesses')
SPEC = {59: 'icosa', 71: 'klein', 73: 'hesse_sub', 83: 'singer:19:1', 89: 'icosa', 97: 'hesse', 101: 'icosa',
        103: 'hesse_sub', 107: 'singer:127:1', 109: 'singer:21:1', 113: 'klein', 137: 'singer:73:1', 139: 'hesse',
        151: 'kr:3', 157: 'kr:3', 167: 'kr:3', 179: 'kr:3', 181: 'kr:3', 193: 'kr:3'}
NNULL = int(os.environ.get('NNULL', '6'))


def wpath(p):
    return os.path.join(SW, 'p%d_K7.txt' % p) if p < 150 else os.path.join(KC, 'p%d_K8_kr_3.txt' % p)


def loads_all(S, p):
    """loads of all p^2+p+1 lines (for verification)."""
    h = dual_load(np.array(S), p)
    vert = np.zeros(p, int); inf = 0
    for (x, y, z) in S:
        if z % p:
            vert[x * pow(z, p - 2, p) % p] += 1
        else:
            inf += 1
            if x % p == 0:
                vert += 1                      # (0:1:0) on every vertical line
    return np.concatenate([h.ravel(), vert, [inf]])


def null_group(p, spec, K, s0, rng, want, wset=None, window=0.25):
    inst = os.path.join(WORK, 'p%d_%s.txt' % (p, spec.replace(':', '_')))
    if not os.path.exists(inst):
        BI.build(p, spec, inst)
    reps = BI.read_reps(inst)
    sols, seen = [], set()
    for seed in range(1, 400):
        if len(sols) >= want:
            break
        r = subprocess.run([os.path.join(LS, 'lsinv'), inst, str(K), str(int(rng.integers(1, 10**9))), '3', 'ls'],
                           capture_output=True, text=True)
        ln = [l for l in r.stdout.splitlines() if l.startswith('SOL')]
        if not ln:
            continue
        orbs = tuple(sorted(int(t) for t in ln[0].split()[1:]))
        if orbs in seen:
            continue
        seen.add(orbs)
        size = sum(reps[o][3] for o in orbs)
        if abs(size - s0) > window * s0:
            continue
        S = BI.expand(p, spec, [reps[o][:3] for o in orbs])
        if wset is not None and set(S) == wset:
            continue                              # the witness itself
        L = loads_all(S, p)
        assert L.min() >= 1 and L.max() <= K, (L.min(), L.max())
        sols.append((spec, S))
    return sols


def greedy(p, s, K, rng):
    P = [(x, y, 1) for x in range(p) for y in range(p)] + [(x, 1, 0) for x in range(p)] + [(1, 0, 0)]
    for _ in range(20):
        hl = np.zeros((p, p), int); vert = np.zeros(p, int); inf = 0; ch = []
        m = np.arange(p)
        for i in rng.permutation(len(P)):
            x, y, z = P[i]
            if z:
                b = (y - m * x) % p
                if hl[m, b].max() < K and vert[x] < K:
                    hl[m, b] += 1; vert[x] += 1; ch.append(P[i])
            else:
                continue                         # affine-only greedy (as in W46), points at infinity skipped
            if len(ch) == s:
                return ch
    return None


def record(fh, **kw):
    fh.write(json.dumps(kw) + '\n'); fh.flush()


if __name__ == '__main__':
    rng = np.random.default_rng(4949)
    with open(OUT, 'a') as fh:
        for p in map(int, sys.argv[4:]):
            K = 7 if p < 150 else 8
            spec = SPEC[p]
            S = sorted(read(wpath(p), p))
            L = loads_all(S, p); assert L.min() >= 1 and L.max() <= K
            t = time.time()
            r = n3_split(dual_load(np.array(S), p), p)
            record(fh, p=p, kind='witness', spec=spec, s=len(S), **r, sec=round(time.time() - t, 1))
            print(p, 'witness', len(S), r, flush=True)
            nulls = null_group(p, spec, K, len(S), rng, NNULL, set(S))
            if len(nulls) < 3:                    # few solutions in the size window: any size
                nulls += null_group(p, spec, K, len(S), rng, NNULL - len(nulls), set(S), window=10.0)
            if spec.startswith('kr:'):
                others = [f'kr:{x}' for x in groups.kr_classes(p, K) if x != 3]
                rng.shuffle(others)
                for sp in others[:6]:
                    nulls += null_group(p, sp, K, len(S), rng, 1)
                    if len(nulls) >= NNULL + int(os.environ.get("NOTHER", "3")):
                        break
            for sp, T in nulls:
                r = n3_split(dual_load(np.array(T), p), p)
                record(fh, p=p, kind='null_group', spec=sp, s=len(T), **r)
                print(p, 'null', sp, len(T), r, flush=True)
            ng = int(os.environ.get('NGREEDY', '2'))
            for _ in range(ng):
                T = greedy(p, len(S), K, rng)
                if T is None:
                    record(fh, p=p, kind='null_greedy', fail=True); continue
                r = n3_split(dual_load(np.array(T), p), p)
                record(fh, p=p, kind='null_greedy', s=len(T), **r)
                print(p, 'greedy', len(T), r, flush=True)
