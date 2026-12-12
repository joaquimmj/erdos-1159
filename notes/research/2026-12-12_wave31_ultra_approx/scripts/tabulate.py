"""Markdown tables from ../data/*.jsonl."""
import json, os
D = '../data/'
def rows(f): return [json.loads(l) for l in open(D + f)] if os.path.exists(D + f) else []
A = rows('analysis_q9.jsonl') + rows('analysis.jsonl')
print('| set | q | |S| | max load | elation max ov/|S| | homology max ov/|S| | identity | E ov (MC / exact) | max ov random g | |Stab_PGL| | max nontriv frame-ov | |R| cross-ratios | R in subfield |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for r in A:
    st = r.get('stab_order', '-'); mx = r.get('max_nontriv', '-')
    print(f"| {r['label']} | {r['q']} | {r['size']} | {r['maxload']} | {r['el_max_ratio']:.2f} | {r['ho_max_ratio']:.2f} | {'ok' if r['el_ident_ok'] and r['ho_ident_ok'] else 'FAIL'} ({r.get('axes_used', 'all')} axes) | {r['rand_mean']:.2f} / {r['rand_pred']:.2f} | {r['rand_max']} | {st} | {mx} | {r.get('R', '-')} | {r.get('in_proper_subfield', '-')} |")
print()
print('| set | q | |S| | conic max | cubic max | cubic mean | samples |')
print('|---|---|---|---|---|---|---|')
for r in rows('curves.jsonl'):
    print(f"| {r['label']} | {r['q']} | {r['size']} | {r['conic_max']} | {r['cubic_max']} | {r['cubic_mean']:.2f} | {r['samples']} |")
print()
print('| set | q | |S| | m3 exact / MC | m4 exact / MC | frame part of m4 | |X_1/2| Markov bound / |G| |')
print('|---|---|---|---|---|---|---|')
for r in rows('moments.jsonl'):
    print(f"| {r['label']} | {r['q']} | {r['size']} | {r['m3']:.1f} / {r['mc3']:.1f} | {r['m4']:.1f} / {r['mc4']:.1f} | {r['m4_frames_part']:.1f} | {r['Xhalf_density_bound']:.3g} |")
