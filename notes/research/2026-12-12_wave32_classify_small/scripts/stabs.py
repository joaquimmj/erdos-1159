"""Stabiliser orders (PGammaL) of one representative per chosen fingerprint.  usage: python3 stabs.py"""
import json, collections, geo
rows = [json.loads(l) for l in open('out/all_invariants.jsonl')]
want = [(9, 4, 18), (9, 4, 19), (9, 4, 20), (9, 4, 22), (9, 5, 21), (13, 5, 21), (11, 4, 21)]
done = collections.Counter(); P = {}
for r in rows:
    k = (r['q'], r['C'], r['size'])
    if k in want and done[k] < 2:
        done[k] += 1
        pl = P.setdefault(r['q'], geo.Plane(r['q']))
        imgs, nf, st = pl.frame_images(r['S'])
        print(k, 'spec', r['spec'], 'tang', r['tang_hist'], 'hilbert', r['hilbert'], 'stab', st,
              'canon', min(tuple(sorted(I)) for I in imgs)[:6], flush=True)
