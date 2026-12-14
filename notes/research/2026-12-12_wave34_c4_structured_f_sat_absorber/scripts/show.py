import json, sys
for fn in sys.argv[1:]:
    for l in open(fn):
        r = json.loads(l)
        print(r['q'], r['f'], r['C'], r['res'], r.get('t_solve', r.get('wall')), r.get('size', ''), r.get('cap_f', ''), r.get('missing_lines', ''))
