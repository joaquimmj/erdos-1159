"""Summarise ../out/census.jsonl into ../out/census_table.md (markdown) and print aggregate kill statistics."""
import os, json, collections
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out')
recs = [json.loads(l) for l in open(os.path.join(OUT, 'census.jsonl'))]
rows = []
agg = collections.Counter()
for r in recs:
    if 'skip' in r:
        rows.append('| %s | %d | — | %d | skipped: %s |' % (r['label'], r['q'], r['s'], r['skip'])); continue
    b, ba = r['best'] or {}, r['best_adm'] or {}
    lab = r['label'].replace('2026-12-', '').replace('/witnesses/', '/').replace('W3-sporadic/coords/', '')
    prime = r['p'] == r['q']
    rows.append('| %s | %d | %d | %d | %+.2f | %d | %d | %d | %d | %s | %s | %d / %d | %.1f |' % (
        lab, r['q'], r['C'], r['s'], r['rel'], r['max_clean'], r['Nd_max'], r['Nd_max_adm'], r['pure'],
        '%d (d0=%d%s)' % (b['size'], b['d0'], '' if b.get('adm') else ', inadm') if b else '—',
        '%d (d0=%d, B=%.1f)' % (ba['size'], ba['d0'], ba['B']) if ba else '0',
        r['null'], r['null_adm'], r['thr59']))
    if prime and r.get('nviol') is None:
        agg['prime_sets'] += 1
        agg['C=%d' % r['C']] += 1
        a = ba.get('size', 0)
        agg['adm_aligned<=5p/9'] += a <= r['thr59']
        agg['any_aligned<=5p/9'] += b.get('size', 0) <= r['thr59']
        agg['Ndadm<=5p/9'] += r['Nd_max_adm'] <= r['thr59']
        agg['Ndadm==0'] += r['Nd_max_adm'] == 0
        agg['adm_aligned>null_adm+1'] += a > r['null_adm'] + 1
        agg['max_adm_aligned'] = max(agg['max_adm_aligned'], a)
        agg['max_any_aligned'] = max(agg['max_any_aligned'], b.get('size', 0))
        if ba:
            rt = ba['size'] / ba['B']
            if rt > agg.get('max_ratio', (0,))[0]:
                agg['max_ratio'] = (round(rt, 3), r['label'][-30:], ba['size'], ba['B'])
        agg['max_pure'] = max(agg['max_pure'], r['pure'])
        if abs(r['rel']) <= 0.15:
            agg['centre_sets'] += 1
            agg['centre_adm_aligned<=5p/9'] += a <= r['thr59']
    elif not prime or r.get('nviol') is not None:
        if ba:
            key = 'char_ratio' if not prime else 'nearmiss_ratio'
            rt = ba['size'] / ba['B']
            if rt > agg.get(key, (0,))[0]:
                agg[key] = (round(rt, 3), r['label'][-30:], ba['size'], ba['B'])
hdr = ('| set | q | C | s | (s − centre)/q | max clean dirs on a line | max class N_d (all lines) | max admissible class '
       '(all lines) | max pure (d0 = 0) | max aligned, any d0 (sampled lines) | max aligned, A2-admissible (sampled) '
       '| null any / adm | 5q/9 |\n|' + '---|' * 13)
open(os.path.join(OUT, 'census_table.md'), 'w').write(hdr + '\n' + '\n'.join(rows) + '\n')
print(dict(agg))
