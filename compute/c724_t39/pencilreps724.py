"""Canonical pencils at P0 (same rule as compute/c624_t36/pencilreps.py, written independently with an explicit PGL(2,p)):
lines through P0 = PG(1,p): slope mu (y = mu x) and INF (= L0, x = 0). A pencil tau assigns a size 1..4 to each line with
tau(INF) = 1, tau(0) = tau(1) = 4. A frame (L0, L1, L2) (tau(L0) = 1, tau(L1) = tau(L2) = 4, L1 != L2) is sent to (INF, 0, 1)
by a unique Moebius map g (the pencil action of the normalising collineation, ENCODING.md §5 steps 1, 2, 5 reach every
frame; steps 3, 4, 6 fix every line through P0). Keep tau iff its string (tau(2..p-1)) is lexicographically minimal over
the strings of tau o g^-1 for all frames.
usage: python3 pencilreps724.py n4 n1 n2 n3  (counts among the slopes 2..p-1)  > reps.txt; lines 'M T B2 B3'
self-test: python3 pencilreps724.py --test (reproduces compute/c624_t36/reps.txt).
orbit check: python3 pencilreps724.py --orbits n4 n1 n2 n3 (added in compute/c724_t39; independent of the lex-min rule)."""
import itertools, sys
p = 13; INF = p; PTS = list(range(p)) + [INF]
def act(m, x):
    a, b, c, d = m
    if x == INF: return INF if c == 0 else a * pow(c, -1, p) % p
    num, den = (a*x + b) % p, (c*x + d) % p
    return INF if den == 0 else num * pow(den, -1, p) % p
G = {}
for m in itertools.product(range(p), repeat=4):
    if (m[0]*m[3] - m[1]*m[2]) % p == 0: continue
    key = (act(m, INF), act(m, 0), act(m, 1))   # g^-1 images: g^-1 sends (INF,0,1) to key
    G.setdefault(key, [act(m, x) for x in PTS])
assert len(G) == (p+1)*p*(p-1)
def reps(n4, n1, n2, n3):
    out = []; total = 0
    sl = list(range(2, p))
    for M in itertools.combinations(sl, n4):
        r1 = [m for m in sl if m not in M]
        for T in itertools.combinations(r1, n1):
            r2 = [m for m in r1 if m not in T]
            for B2 in itertools.combinations(r2, n2):
                B3 = tuple(m for m in r2 if m not in B2); assert len(B3) == n3
                tau = {INF: 1, 0: 4, 1: 4}
                for S_, v in ((M, 4), (T, 1), (B2, 2), (B3, 3)):
                    for m in S_: tau[m] = v
                total += 1
                own = tuple(tau[m] for m in sl); ok = True
                for L0 in [x for x in PTS if tau[x] == 1]:
                    for L1, L2 in itertools.permutations([x for x in PTS if tau[x] == 4], 2):
                        gi = G[(L0, L1, L2)]  # x -> g^-1(x)
                        if tuple(tau[gi[m]] for m in sl) < own: ok = False; break
                    if not ok: break
                if ok: out.append((M, T, B2, B3))
    return out, total
fmt = lambda r: ' '.join(','.join(map(str, part)) for part in r)
if __name__ == '__main__':
    if sys.argv[1] == '--orbits':  # independent completeness check: the PGL(2,p)-orbits of the reps partition all pencils
        n = tuple(map(int, sys.argv[2:6])); r, tot = reps(*n); seen = {}
        for ri, (M, T, B2, B3) in enumerate(r):
            tau = {INF: 1, 0: 4, 1: 4}
            for S_, v in ((M, 4), (T, 1), (B2, 2), (B3, 3)):
                for m in S_: tau[m] = v
            for gi in G.values():  # every element of PGL(2,p) occurs as some gi (x -> g^-1(x))
                img = {gi[x]: tau[x] for x in PTS}   # the pencil tau o g
                if img[INF] == 1 and img[0] == 4 and img[1] == 4:
                    key = tuple(img[m] for m in range(2, p)); assert seen.setdefault(key, ri) == ri, 'two reps in one orbit'
        cnt = {v: list(n)[i] for i, v in enumerate((4, 1, 2, 3))}
        assert len(seen) == tot and all(sum(1 for c in key if c == v) == cnt[v] for key in seen for v in cnt)
        print(f'orbit check ok: the {len(r)} reps lie in distinct orbits whose normalised members are all {tot} pencils')
    elif sys.argv[1] == '--test':
        r, tot = reps(4, 4, 1, 2)
        ref = [l.split() for l in open(__import__('os').environ.get('REPO', __import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '../..'))) + '/compute/c624_t36/reps.txt') if l.strip()]
        assert [fmt(x).split() for x in r] == ref, 'mismatch with c624_t36/reps.txt'
        print(f'self-test ok: {len(r)} of {tot} (= compute/c624_t36/reps.txt)')
    else:
        r, tot = reps(*map(int, sys.argv[1:5]))
        for x in r: print(fmt(x) if all(x) else ' '.join(','.join(map(str, part)) or '-' for part in x))
        print(f'{len(r)} canonical of {tot} pencils', file=sys.stderr)
