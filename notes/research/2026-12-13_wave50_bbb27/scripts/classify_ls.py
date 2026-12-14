"""Classify (1..4)-sets from ls27 output ("SOL s: ids") by the Theorem-C3 type: decompose v = (1 - x_L) mod 3 into
<= 3 pencils (checker 1, gf.py), label triangle/collinear and A/B centres; dedupe by sorted id tuple; write json lines
with coordinates (for check2.py, the independent checker).
Usage: python3 classify_ls.py h ls_output out.jsonl"""
import sys, json, itertools
import gf


def ctype(P, S):
    q = P.F.q
    x = P.loads(S)
    if min(x) < 1 or max(x) > 4:
        return None, x
    v = [(1 - t) % 3 for t in x]
    cand = []
    for i in range(P.N):
        vals = [v[j] for j in P.ptlines[i]]
        for lam in (1, 2):
            if vals.count(lam) >= q - 1:
                cand.append((i, lam))
    Ss = set(S)
    for c in range(4):
        for comb in itertools.combinations(cand, c):
            if len({i for i, _ in comb}) < c:
                continue
            w = [0] * P.N
            for i, lam in comb:
                for j in P.ptlines[i]:
                    w[j] = (w[j] + lam) % 3
            if w == v:
                cs = [i for i, _ in comb]
                shape = ''
                if c == 3:
                    a, b, d = cs
                    lab = set(P.ptlines[a]) & set(P.ptlines[b])
                    shape = 'c' if d in P.lines[lab.pop()] else 't'
                ab = ''.join(sorted('A' if i in Ss else 'B' for i in cs))
                return shape + ab, x
    return 'none', x


def main():
    h = int(sys.argv[1])
    P = gf.Plane(h)
    seen = set()
    out = open(sys.argv[3], 'w')
    stats = {}
    for line in open(sys.argv[2]):
        if not line.startswith('SOL'):
            continue
        ids = tuple(sorted(int(t) for t in line.split(':')[1].split()))
        if ids in seen:
            continue
        seen.add(ids)
        t, x = ctype(P, list(ids))
        key = (len(ids), t)
        stats[key] = stats.get(key, 0) + 1
        out.write(json.dumps({'size': len(ids), 'type': t, 'tvec': [x.count(k) for k in range(6)],
                              'points': [P.pts[i] for i in ids]}) + '\n')
    for k in sorted(stats, key=str):
        print(k, stats[k])


if __name__ == '__main__':
    main()
