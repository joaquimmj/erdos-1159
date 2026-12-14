"""Tables from out/main3.jsonl (cubics) and out/quart.jsonl (quartics)."""
import json, math, sys, os
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'out')


def fm(p, s, d):
    """first-moment prediction: least m with p^{N_d-1} P(Bin(p+1, rho) >= m) < 1 (heuristic)."""
    N = (d + 1) * (d + 2) // 2; n = p + 1; rho = s / (p * p + p + 1)
    tail = 1.0
    pmf = [math.comb(n, k) * rho ** k * (1 - rho) ** (n - k) for k in range(n + 1)]
    for m in range(n + 1):
        t = sum(pmf[m:])
        if p ** (N - 1) * t < 1: return m
    return n


def load(fn):
    R = defaultdict(list)
    if not os.path.exists(fn): return R
    for ln in open(fn):
        r = json.loads(ln); R[(r['tag'], r['deg'])].append(r)
    return R


def fmt(x):
    return '–' if x is None else str(x)


def table(R, deg, f):
    rows = []
    keys = sorted(R, key=lambda k: (R[k][0]['p'], k[0]))
    print('| set | p | s | C | |G| | W inv (exact part) | best W curve | RG inv | U inv(ex) | K inv(ex) | W gen | U gen | K gen | rand-fam k95 pts | fm | 0.2p | 0.3p |', file=f)
    print('|' + '---|' * 19, file=f)
    for k in keys:
        if k[1] != deg: continue
        rs = R[k]; W = [r for r in rs if r['kind'] == 'W']
        if not W: continue
        W = W[0]; p = W['p']
        get = lambda kind: [r for r in rs if r['kind'] == kind]
        rg = '/'.join(fmt(r['inv']['best']) for r in get('RG')) or '–'
        U = get('U'); K = get('K')
        bd = W['inv'].get('best_desc') or {}
        desc = ('%d/%d on |E(F_p)|=%d, sing %d, ord %d, dim %d %s' % (bd['m'], bd['raw'], bd['nE'], bd['sing'], bd['order'], bd['dim'], bd['mode'])) if bd else '–'
        g = lambda r: fmt((r.get('gen') or {}).get('m')) if r.get('gen') else '–'
        print('| %s | %d | %d | %d | %d | %s (%s) | %s | %s | %s | %s | %s | %s | %s | %s | %d | %d | %d |' % (
            k[0], p, W['s'], W['C'], W['G'], fmt(W['inv'].get('best')), fmt(W['inv'].get('exact_best')), desc, rg,
            fmt(U[0]['inv'].get('exact_best')) if U else '–', fmt(K[0]['inv'].get('exact_best')) if K else '–',
            g(W), g(U[0]) if U else '–', g(K[0]) if K else '–', fmt(W['inv'].get('rand_k95_max')),
            fm(p, W['s'], deg), math.ceil(0.2 * p), math.ceil(0.3 * p)), file=f)


def trend(R, deg, f):
    """fraction of witnesses whose best curve (any scan) has m* >= 0.3p, by p-range; same for controls."""
    bins = [(59, 100), (101, 140), (141, 200)]
    print('\nFraction with a degree-%d curve carrying >= 0.3p (resp. >= 0.2p) points of the set (best of inv and gen scans):' % deg, file=f)
    for kind in ('W', 'RG', 'U', 'K'):
        line = []
        for lo, hi in bins:
            tot = n3 = n2 = 0
            for k, rs in R.items():
                if k[1] != deg: continue
                for r in rs:
                    if r['kind'] != kind or not (lo <= r['p'] <= hi): continue
                    if kind == 'W' and 'anneal' in r['tag']: continue
                    best = max([x for x in [r['inv'].get('best'), (r.get('gen') or {}).get('m')] if x is not None], default=0)
                    tot += 1; n3 += best >= 0.3 * r['p']; n2 += best >= 0.2 * r['p']
            line.append('p %d-%d: %d/%d (%d/%d)' % (lo, hi, n3, tot, n2, tot))
        print('- %s: ' % kind + '; '.join(line), file=f)


if __name__ == '__main__':
    with open(os.path.join(OUT, 'summary.txt'), 'w') as f:
        R3 = load(os.path.join(OUT, 'main3.jsonl'))
        print('## Cubics\n', file=f); table(R3, 3, f); trend(R3, 3, f)
        R4 = load(os.path.join(OUT, 'quart.jsonl'))
        print('\n## Quartics\n', file=f); table(R4, 4, f); trend(R4, 4, f)
    print(open(os.path.join(OUT, 'summary.txt')).read())


def ob_bound(s, N, d):
    """Orbit-Bezout bound: a degree-d curve whose orbit under a group fixing S has N distinct
    members, pairwise without common component, carries m <= s/(2N) + sqrt(s^2/(4N^2) + d^2 s (N-1)/N)."""
    return s / (2 * N) + math.sqrt(s * s / (4 * N * N) + d * d * s * (N - 1) / N)


def ppart(n, primes):
    out = 1
    for q in primes:
        while n % q == 0: n //= q; out *= q
    return out


def certificates(R, f):
    print('\n## Certified upper bounds for all absolutely irreducible cubics (Lemma OB + exact invariant families)\n', file=f)
    print('Let Rp = primes l such that some eigenspace family of an element of order l was scanned only by random nets. '
          'A curve escaping the exact families has a stabiliser H in G all of whose prime-order elements have order in Rp, '
          'so |H| <= |G|_Rp and its orbit has N >= |G|/|G|_Rp members; Lemma OB then bounds it.\n', file=f)
    print('| set | p | s | |G| | max over exact families | Rp | N_min | OB(N_min) | certified max | /p |', file=f)
    print('|---|---|---|---|---|---|---|---|---|---|', file=f)
    for k in sorted(R, key=lambda k: (R[k][0]['p'], k[0])):
        if k[1] != 3: continue
        Wr = [r for r in R[k] if r['kind'] == 'W']
        if not Wr or Wr[0]['G'] == 1: continue
        r = Wr[0]; p = r['p']; s = r['s']; G = r['G']
        tau = max(5, math.ceil(0.2 * p))
        ex = [x['m'] for x in r['inv_all'] if x['mode'] in ('exact', 'single')]
        exm = max(ex, default=0)
        Rp = sorted({x['order'] for x in r['inv_all'] if x['mode'] == 'rand'} | {o for (o, l, d) in (r.get('skipped') or [])})
        Nmin = G // ppart(G, Rp)
        ob = ob_bound(s, Nmin, 3) if Nmin > 1 else float('inf')
        cert = max(exm, math.floor(ob)) if Nmin > 1 else None
        print('| %s | %d | %d | %d | %s | %s | %d | %s | %s | %s |' % (k[0], p, s, G, exm if exm else '< %d' % tau,
              ','.join(map(str, Rp)) or '–', Nmin, '%.1f' % ob if Nmin > 1 else '–', cert if cert else 'none',
              '%.2f' % (cert / p) if cert else '–'), file=f)


if __name__ == '__main__':
    with open(os.path.join(OUT, 'summary.txt'), 'a') as f:
        certificates(load(os.path.join(OUT, 'main3.jsonl')), f)
