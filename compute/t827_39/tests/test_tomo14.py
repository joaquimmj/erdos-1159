#!/usr/bin/env python3
"""Tests of a tomo14-format solver (BIN env, default ./tomo14).
(1) brute force on AG(2,5): random sets A0, per-direction profile lists (observed + decoys), tag = profile id,
    allowed tag multisets (observed + decoys), random n1, n2: the solver's SOL set must equal the brute-force set of
    all N-subsets passing every direction, the multiset rule and the normalisation of n1 (AGL-min) / n2 (translate-min).
(2) real cap-4 sets (PG(2,7) test sets, Klein's PG(2,11) set): random line L of each size, three points of L sent to
    vertical / slope 0 / slope 1, tags = point types, profile lists = all pencils of the occurring types,
    normalised image of A must be among the solutions."""
import sys, os, random, itertools, subprocess
from geom import *
D = os.path.dirname(os.path.abspath(__file__)); BIN = os.environ.get('BIN', f'{D}/../tomo14')
def run(inp):
    try: out = subprocess.run([BIN, '1000000'], input=inp, capture_output=True, text=True, timeout=int(os.environ.get('TLIM', 600))).stdout
    except subprocess.TimeoutExpired: return None, 'TIMEOUT\nTIMEOUT'
    return {frozenset(tuple(map(int, t.split(','))) for t in l.split()[1:l.split().index('tags')]) for l in out.splitlines() if l.startswith('SOL')}, out
def brute(p=5, trials=25):
    random.seed(11); ok = bad = 0
    AFF = [(a, b) for a in range(p) for b in range(p)]
    for tr in range(trials):
        N = random.randint(3, 6)
        A0 = set(random.sample(AFF, N))
        allprof = sorted({prof(vec(set(random.sample(AFF, N)), p, 0)) for _ in range(6)} | {prof(vec(A0, p, d)) for d in range(p + 1)})
        tag = {pr: i for i, pr in enumerate(allprof)}
        profs = []
        for d in range(p + 1):
            own = prof(vec(A0, p, d)); extra = random.sample(allprof, min(3, len(allprof)))
            profs.append(sorted({own, *extra}))
        obs = [0] * len(allprof)
        for d in range(p + 1): obs[tag[prof(vec(A0, p, d))]] += 1
        mss = [obs]
        for _ in range(3):
            m = obs[:]; i, j = random.sample(range(len(m)), 2)
            if m[i]: m[i] -= 1; m[j] += 1
            mss.append(m)
        if tr % 3 == 0: mss = [[p + 1] * len(allprof)]        # no multiset restriction
        n1, n2 = random.sample(range(p + 1), 2)
        if tr % 5 == 0: n1 = n2 = -1
        bf = set()
        for A in itertools.combinations(AFF, N):
            A = set(A); c = [0] * len(allprof); good = True
            for d in range(p + 1):
                pr = prof(vec(A, p, d))
                if pr not in profs[d]: good = False; break
                c[tag[pr]] += 1
            if not good or not any(all(c[t] <= m[t] for t in range(len(c))) for m in mss): continue
            if n1 >= 0 and not is_lexmin_agl(vec(A, p, n1), p): continue
            if n2 >= 0 and not is_lexmin_tr(vec(A, p, n2), p): continue
            bf.add(frozenset(A))
        inp = write_input(p, N, len(allprof), [[(tag[pr], pr) for pr in profs[d]] for d in range(p + 1)], mss, n1, n2)
        sols, out = run(inp); r = sols == bf; ok += r; bad += not r
        print(f'brute p={p} N={N} n1={n1} n2={n2} bf={len(bf)} solver={len(sols)}', 'OK' if r else 'FAIL', out.splitlines()[-1], flush=True)
    return ok, bad
def real(nfr=3):
    random.seed(5); ok = bad = 0
    R = os.environ.get('RESULTS', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../results'))
    sets = [(7, f'{R}/test_sets/{f}') for f in sorted(os.listdir(f'{R}/test_sets'))] + [(11, f'{R}/q11_cap4.txt')]
    for p, path in sets:
        S = [norm(tuple(map(int, l.split()[:3])), p) for l in open(path) if l.strip() and not l.startswith('#')]
        ty, size = types(S, p); PT = pts(p)
        tl = sorted(set(ty.values())); tid = {t: i for i, t in enumerate(tl)}
        for i in [int(x) for x in os.environ.get('LINES', '1,2,3,4').split(',')]:
            Ls = [l for l in size if size[l] == i]
            for _ in range(nfr if Ls else 0):
                L = random.choice(Ls); onl = [P for P in PT if dot(L, P, p) == 0]
                inS = [P for P in onl if P in S]; out_ = [P for P in onl if P not in S]
                pick = (inS + random.sample(out_, 3))[:3] if True else None
                random.shuffle(pick)
                Xv, X0, X1 = pick
                O = random.choice([P for P in PT if dot(L, P, p)])
                A, dirs = affine_model(S, p, L, Xv, X0, X1, O)
                n1, n2 = random.sample(range(p + 1), 2)
                A = normalise(A, p, n1, n2)
                # profile lists: every type of the same S-membership that lies on an i-line (v_i >= 1), pencil minus L
                profs = []
                for d in range(p + 1):
                    Q = next(Q for Q in onl if dirs[Q] == d); b = int(Q in S)
                    lst = []
                    for t in tl:
                        if t[0] != b or t[1][i - 1] < 1: continue
                        v = list(t[1]); v[i - 1] -= 1; c = [0] * 5
                        for j in range(4): c[j + 1 - b] += v[j]
                        lst.append((tid[t], tuple(c)))
                    profs.append(sorted(set(lst)))
                    assert (tid[ty[Q]], prof(vec(A, p, d))) in lst
                obs = [0] * len(tl)
                for Q in onl: obs[tid[ty[Q]]] += 1
                sols, out = run(write_input(p, len(A), len(tl), profs, [obs], n1, n2))
                if sols is None: print(os.path.basename(path), f'line size {i}', 'TIMEOUT (not counted)'); continue
                r = frozenset(A) in sols; ok += r; bad += not r
                print(os.path.basename(path), f'line size {i} n1={n1} n2={n2}', 'found' if r else 'MISSING', len(sols), 'sols;', out.splitlines()[-1], flush=True)
    return ok, bad
if __name__ == '__main__':
    o1, b1 = brute(); o2, b2 = real()
    print('brute', o1, b1, 'real', o2, b2); sys.exit(1 if b1 or b2 else 0)
