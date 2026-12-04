#!/usr/bin/env python3
"""Close one q = 13 case (k, s), or some of its (t, M) items, by adaptive cube-and-conquer with checked proofs.
Items: all (t, M), t in reps_t(13), M in canon_X(13, k) (part G NOTE_reductions §1 R4+R5; ENCODING §§8, 10), base CNF F =
`gen2.py 13 k s --drop pt,t4 --l1 t --p0 M --size2` (= knuth.cnf_text(k, s, t, M, None, [])).
Per item: march_cu -d D (deterministic) gives cubes c_1..c_n. Coverage: CaDiCaL + drat-trim on the negated cubes alone
('cover-pure'), or on F + negated cubes ('cover-F') if the pure check is not UNSAT (march refuted leaves).
Cube j of item i goes to chunk (g + j) % chunks, g = running cube count. Each cube: F + cube units, CaDiCaL with the
cap of its level, DRAT, drat-trim. On TIMEOUT (and level < len(caps)) the node F + cube is re-cubed by march_cu -d D2,
its sub-cubes get their own coverage line (relative to F + cube) and are solved recursively (label i.j.j2...).
A node is closed iff its line says UNSATISFIABLE [s VERIFIED], or it was split, its cover line says s VERIFIED and all
its sub-nodes are closed. The case is closed iff every item's cover line and all its top cubes are closed (over all
chunks), and all chunks printed the same item cnf/cubefile sha256.
Lines: item / cover-pure|cover-F / cube <case> <label> <verdict> ... / split <case> <label> ... / todo <case> <label>
usage: cnc_case.py k s chunk chunks [--depth 8] [--depth2 6] [--caps 900,3600] [--checkcap 5400] [--items i,j,..]
       [--deadline s] [--work dir] [--todo logfile (resume the 'todo' nodes listed there)]
"""
import hashlib, os, re, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from knuth import cnf_text, P
from gen2 import reps_t, canon_X

H = lambda b: hashlib.sha256(b).hexdigest()
Hf = lambda p: H(open(p, 'rb').read())


class Run:
    def __init__(s, av):
        opt = lambda f, d: av[av.index(f) + 1] if f in av else d
        s.D, s.D2 = int(opt('--depth', 8)), int(opt('--depth2', 6))
        s.caps = [int(x) for x in opt('--caps', '900,3600').split(',')]
        s.checkcap = int(opt('--checkcap', 5400))
        s.work = opt('--work', 'out/cnc'); os.makedirs(s.work, exist_ok=True)
        s.deadline = time.time() + float(opt('--deadline', '1e9'))
        s.T = os.environ['TOOLS']
        s.f, s.d = os.path.join(s.work, 'x.cnf'), os.path.join(s.work, 'x.drat')

    def solve(s, text, cap):
        open(s.f, 'w').write(text)
        t0 = time.time()
        o = subprocess.run(['timeout', str(cap), os.path.join(s.T, 'cadical'), '-q', s.f, s.d], capture_output=True, text=True).stdout
        st = time.time() - t0
        v = next((l[2:].strip() for l in o.splitlines() if l.startswith('s ')), 'TIMEOUT')
        chk, ct, hp = '-', 0.0, '-'
        if v == 'UNSATISFIABLE':
            t1 = time.time()
            r = subprocess.run(['timeout', str(s.checkcap), os.path.join(s.T, 'drat-trim'), s.f, s.d, '-t', str(s.checkcap)],
                               capture_output=True, text=True).stdout
            ct = time.time() - t1
            chk = next((l.strip() for l in r.replace('\r', '\n').splitlines() if l.startswith('s ')), 'check-timeout')
            hp = Hf(s.d)
        return v, st, chk, ct, Hf(s.f), hp, o

    def march(s, text, depth):
        base = os.path.join(s.work, 'm.cnf'); icnf = base + '.icnf'
        open(base, 'w').write(text)
        mo = subprocess.run([os.path.join(s.T, 'march_cu'), base, '-d', str(depth), '-o', icnf], capture_output=True, text=True).stdout
        ref = int(re.search(r'including (\d+) refuted', mo).group(1))
        C = [list(map(int, l.split()[1:-1])) for l in open(icnf) if l.startswith('a ')]
        h = Hf(icnf); os.remove(icnf); os.remove(base)
        return C, ref, h

    def cover(s, case, label, nv, body_with_units, C, cap):
        neg = "".join(" ".join(str(-x) for x in c) + " 0\n" for c in C)
        v, st, chk, ct, hc, hp, _ = s.solve(f"p cnf {nv} {len(C)}\n" + neg, cap); kind = 'cover-pure'
        if v != 'UNSATISFIABLE':
            nb = body_with_units.count('\n')
            v, st, chk, ct, hc, hp, _ = s.solve(f"p cnf {nv} {nb + len(C)}\n" + body_with_units + neg, cap); kind = 'cover-F'
        print(f"{kind} {case} {label} {v} nv={nv} solve={st:.1f} check={ct:.1f} [{chk}] cnf={hc} proof={hp}", flush=True)

    def node(s, case, label, nv, body, lits, level):
        units = "".join(f"{x} 0\n" for x in lits)
        text = f"p cnf {nv} {body.count(chr(10)) + len(lits)}\n" + body + units
        v, st, chk, ct, hc, hp, o = s.solve(text, s.caps[level])
        if v == 'SATISFIABLE': open(os.path.join(s.work, f'{case}-{label}.model'), 'w').write(o)
        print(f"cube {case} {label} {v} solve={st:.1f} check={ct:.1f} [{chk}] cnf={hc} proof={hp} lits={'.'.join(map(str, lits))}", flush=True)
        if v == 'TIMEOUT' and level + 1 < len(s.caps):
            C, ref, h = s.march(text, s.D2)
            print(f"split {case} {label} cubes={len(C)} refuted={ref} cubefile={h} lits={'.'.join(map(str, lits))} list={';'.join('.'.join(map(str, c)) for c in C)}", flush=True)
            s.cover(case, label, nv, body + units, C, s.caps[-1])
            for j, c in enumerate(C):
                if time.time() > s.deadline:
                    print(f"todo {case} {label}.{j} level={level + 1} lits={'.'.join(map(str, lits + c))}", flush=True); continue
                s.node(case, f"{label}.{j}", nv, body, lits + c, level + 1)


def main():
    av = sys.argv[1:]
    k, s_, chunk, chunks = map(int, av[:4])
    R = Run(av)
    opt = lambda f, d: av[av.index(f) + 1] if f in av else d
    TM = [(t, M) for t in reps_t(P) for M in canon_X(P, k)]
    sel = [int(x) for x in opt('--items', '').split(',') if x] or list(range(len(TM)))
    case = f"{k}-{s_}"
    if opt('--todo', None):  # resume: run the nodes of 'todo' lines (from earlier logs), line index % chunks == chunk
        todo = [l.split() for l in open(opt('--todo', None)) if l.startswith(f'todo {case} ')]
        for n, w in enumerate(todo):
            if n % chunks != chunk: continue
            label, d = w[2], dict(x.split('=', 1) for x in w[3:])
            t, M = TM[int(label.split('.')[0])]
            text = cnf_text(k, s_, t, M, None, [])
            head, body = text.split('\n', 1)
            print(f"resume {case} {label} cnf={H(text.encode())}", flush=True)
            if time.time() > R.deadline: print(' '.join(w), flush=True); continue
            R.node(case, label, int(head.split()[2]), body, [int(x) for x in d['lits'].split('.')], int(d['level']))
        return
    print(f"case {case} items={len(TM)} selected={len(sel)} depth={R.D} depth2={R.D2} caps={R.caps} chunk={chunk}/{chunks}", flush=True)
    g = 0
    for i in sel:
        t, M = TM[i]
        text = cnf_text(k, s_, t, M, None, [])
        head, body = text.split('\n', 1)
        nv = int(head.split()[2])
        C, ref, h = R.march(text, R.D)
        print(f"item {case} {i} t={t} M={'.'.join(map(str, M))} cnf={H(text.encode())} cubes={len(C)} refuted={ref} cubefile={h} list={';'.join('.'.join(map(str, c)) for c in C)}", flush=True)
        if g % chunks == chunk:  # the chunk owning the item's first cube runs the coverage check
            R.cover(case, i, nv, body, C, R.caps[-1])
        for j, c in enumerate(C):
            if (g + j) % chunks != chunk: continue
            if time.time() > R.deadline:
                print(f"todo {case} {i}.{j} level=0 lits={'.'.join(map(str, c))}", flush=True); continue
            R.node(case, f"{i}.{j}", nv, body, c, 0)
        g += max(len(C), 1)
    for x in (R.f, R.d):
        if os.path.exists(x): os.remove(x)


if __name__ == '__main__':
    main()
