# Generalisation of compute/n5h/ext5.py: S = A + exactly NL points of l (|S cap l| = NL; NL = s - 22).
import sys, itertools
p = 13; NL = int(sys.argv[1])
inf = [(1, m) for m in range(p)] + [(0, 1)]
tot = ext = 0; why = {}; nmust = []
for fn in sys.argv[2:]:
    for ln in open(fn):
        if not ln.startswith('SOL'): continue
        f = ln.split(); T = {(1, int(x)) for x in f[1][2:].split(',')}
        A = {tuple(map(int, x.split(','))) for x in f[3].split(';') if x}; tot += 1
        assert len(A) == 22
        cnt = {d: [sum(1 for (a, b) in A if (d[0] * b - d[1] * a) % p == c) for c in range(p)] for d in inf}
        for d in T: assert sorted(cnt[d]) == [1]*10 + [4]*3
        if max(max(v) for v in cnt.values()) > 4: why['5+line'] = why.get('5+line', 0) + 1; continue
        must = [d for d in inf if 0 in cnt[d]]; nmust.append(len(must))
        bad = [d for d in must if 4 in cnt[d] or d in T]
        ok = False
        if not bad and len(must) <= NL:
            for V in itertools.combinations([d for d in inf if d not in T], NL):
                if all(d in V for d in must) and all(4 not in cnt[d] for d in V): ok = True; break
        if ok: ext += 1; print('EXTENDS', ln.strip())
        else: why[(len(must), len(bad) > 0)] = why.get((len(must), len(bad) > 0), 0) + 1
print(f'NL={NL}: {tot} solutions, {ext} extend; #directions with an empty line: min {min(nmust)} max {max(nmust)}; failures {why}')
