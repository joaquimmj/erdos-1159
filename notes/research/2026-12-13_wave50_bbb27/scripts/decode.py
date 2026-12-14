"""Decode a SAT model (solver stdout with 'v' lines) using the .map file; checker 1 (gf.py loads) + C3 type.
Usage: python3 decode.py file.cnf.map solver.out out.json"""
import sys, json
import gf


def main():
    mp = json.load(open(sys.argv[1]))
    lits = set()
    status = None
    for line in open(sys.argv[2]):
        if line.startswith('s '):
            status = line.split()[1]
        if line.startswith('v '):
            lits |= {int(t) for t in line.split()[1:]}
    if status != 'SATISFIABLE':
        print('status', status)
        return
    pts = []
    for orb, v in zip(mp['orbits'], mp['orbit_var']):
        if v in lits:
            pts += [tuple(p) for p in orb]
    P = gf.Plane(mp['h'])
    S = [P.idx[p] for p in pts]
    ld = P.loads(S)
    res = {'h': mp['h'], 'group': mp['group'], 'size': len(S), 'spectrum': sorted(set(ld)), 'points': pts}
    print(json.dumps({k: res[k] for k in ('h', 'group', 'size', 'spectrum')}))
    json.dump(res, open(sys.argv[3], 'w'))


if __name__ == '__main__':
    main()
