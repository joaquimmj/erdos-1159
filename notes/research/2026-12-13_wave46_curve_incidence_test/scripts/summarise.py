"""Tables from out/main.jsonl and out/char3.jsonl -> out/summary.txt"""
import json
import os
from collections import defaultdict
from common import HERE

O = os.path.join(HERE, '..', 'out')


def load(name):
    p = os.path.join(O, name)
    return [json.loads(l) for l in open(p)] if os.path.exists(p) else []


def main():
    rows = load('main.jsonl')
    by = defaultdict(dict)
    order = []
    for r in rows:
        if r.get('fail'):
            continue
        key = r['tag']
        if key not in by:
            order.append(key)
        k = r['kind'].split(':')[0]
        slot = by[key].setdefault(k, {})
        # keep the max over repeated controls of the same kind
        prev = slot.get(r['d'])
        if prev is None or r['maxstar'] > prev['maxstar']:
            slot[r['d']] = r
    out = []
    out.append('m*_d = max #S-points on a degree-d curve, off its line components.  W = witness, U = uniform '
               'random (max over controls), K = random greedy with the witness cap C.  fm = first-moment '
               'prediction for a uniform random set.  conic column: value, then (exact) or (<cert: certified no '
               'irreducible conic with >= cert points).  cubic/quartic: value (exact) or [det95].')
    out.append('%-26s %4s %4s %2s | %-22s %-7s %-7s %3s | %-13s %-4s %-4s %3s | %-10s %-4s %-4s' % (
        'set', 'p', 's', 'C', 'conic W', 'U', 'K', 'fm', 'cubic W', 'U', 'K', 'fm', 'quartic W', 'U', 'K'))
    for key in order:
        w = by[key].get('witness', {})
        u = by[key].get('uniform', {})
        k = by[key].get('capped', {})
        if 2 not in w:
            continue
        c = w[2]
        cs = '%d (exact)' % c['maxstar'] if (c['exact'] or c['maxstar'] >= c['cert']) else '%d (<%d)' % (c['maxstar'], c['cert'])
        def g(dct, d):
            return str(dct[d]['maxstar']) if d in dct else '-'
        cub = w.get(3)
        cubs = '-' if cub is None else ('%d (exact)' % cub['maxstar'] if cub['exact'] else '%d [%d]' % (cub['maxstar'], cub['det95']))
        qu = w.get(4)
        qus = '-' if qu is None else '%d [%d]' % (qu['maxstar'], qu['det95'])
        out.append('%-26s %4d %4d %2d | %-22s %-7s %-7s %3d | %-13s %-4s %-4s %3s | %-10s %-4s %-4s' % (
            key[:26], c['q'], c['s'], c['C'], cs, g(u, 2), g(k, 2), c['fm'], cubs, g(u, 3), g(k, 3),
            cub['fm'] if cub else '-', qus, g(u, 4), g(k, 4)))
    out.append('')
    out.append('characteristic 3 calibration')
    for r in load('char3.jsonl'):
        extra = ('exact' if r.get('exact') else ('cert<%s' % r['cert'] if r.get('cert') else 'det95=%s' % r.get('det95')))
        out.append('%-30s q=%3d s=%3d loads %d..%d d=%d m*=%d (any %d) fm=%d %s  curve=%s' % (
            r['tag'], r['q'], r['s'], r['minload'], r['maxload'], r['d'], r['maxstar'], r['maxany'], r['fm'], extra,
            r['curve']))
    txt = '\n'.join(out)
    open(os.path.join(O, 'summary.txt'), 'w').write(txt + '\n')
    print(txt)


if __name__ == '__main__':
    main()
