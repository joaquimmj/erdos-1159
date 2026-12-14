#!/usr/bin/env python3
"""Deterministic CNF generator and witness expander for compute/c17inv (standard library only).

  gen.py cnf  q C cls k OUT.cnf      write case k (lex variant) of invsat.py to OUT.cnf; print one JSON line
  gen.py wit  q C cls MODEL OUT.txt  MODEL = file with the solver's 'v' lines; write the point set (one 'x y z' per
                                     line, the format of src/verify.py) to OUT.txt; print one JSON line

The CNF is exactly the one of notes/research/2026-12-13_wave61_exact_c17_c19/scripts/solve_cases.py with LEX=1
(same invsat.cases(..., lex=True), same cnf_for, same header and clause order), so its sha256 can be compared with
the cnf_sha256 fields of that directory's out/*.jsonl.
"""
import sys, os, json, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import invsat

def main():
    mode, q, C, cl, a, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6]
    G, lab, no, l, P, cs = invsat.cases(q, C, cl, True)
    if mode == 'cnf':
        k = int(a); c = cs[k]
        nv, cls = invsat.cnf_for(G, lab, no, l, P, c, C)
        with open(out, 'w') as f:
            f.write(f'p cnf {nv} {len(cls)}\n')
            for x in cls: f.write(' '.join(map(str, x)) + ' 0\n')
        h = hashlib.sha256(open(out, 'rb').read()).hexdigest()
        print(json.dumps(dict(q=q, C=C, cls=cl, case=k, ncases=len(cs), T=[G.pts[i] for i in c['T']], Pin=c['Pin'],
                              resid=len(c['resid'] or []), point_orbits=no, vars=nv, clauses=len(cls), cnf_sha256=h)))
    elif mode == 'wit':
        model = set()
        for x in open(a):
            if x.startswith('v '): model.update(int(y) for y in x[2:].split() if int(y) > 0)
        S = [i for i in range(len(G.pts)) if lab[i] + 1 in model]
        with open(out, 'w') as f:
            for i in S: f.write('%d %d %d\n' % G.pts[i])
        print(json.dumps(dict(size=len(S), points=[list(G.pts[i]) for i in S])))
    else:
        raise SystemExit('mode must be cnf or wit')

if __name__ == '__main__':
    main()
