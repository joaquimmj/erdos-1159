"""Driver: for one prime, (1) verify every A-set found by make_asym.py with src/verify.py and
compute/sweep/verify_pairs.py and copy it to ../witnesses/, (2) build U and K controls of the median
A-size, (3) run analyse.py on A-sets, controls and the seed W.
usage: python3 run_stats.py GENLOG OUT.jsonl p NCTRL T2 T3"""
import sys, os, json, subprocess, shutil
import numpy as np
from pgcore import REPO, all_points

HERE = os.path.dirname(os.path.abspath(__file__))
WIT = os.path.join(HERE, '..', 'witnesses')
REF = {  # seed tag -> best invariant cubic of the seed (W49 exact-cubic-richness out/main3.jsonl, inv_best_coef)
    'p59_K7.txt': [1, 0, 34, 40, 0, 20, 0, 49, 0, 28],
    'p83_K7.txt': [65, 76, 12, 41, 16, 1, 60, 8, 42, 57],
    'p73_K7.txt': [1, 0, 0, 0, 60, 0, 1, 0, 0, 1],
    'p103_K7.txt': [1, 0, 0, 0, 19, 0, 1, 0, 0, 1],
    'p139_K8_G36.txt': [78, 0, 0, 0, 1, 0, 78, 0, 0, 78],
}


def capped_random(p, s, C, rng):
    P = all_points(p); load = np.zeros(len(P), dtype=np.int64); ch = []
    for i in rng.permutation(len(P)):
        on = (P @ P[i]) % p == 0
        if load[on].max() < C:
            load[on] += 1; ch.append(i)
            if len(ch) == s: return P[np.array(ch)]
    return None


def verify(path, p, C):
    a = subprocess.run(['python3', os.path.join(REPO, 'src', 'verify.py'), path, str(p), str(C)], capture_output=True, text=True)
    b = subprocess.run(['python3', os.path.join(REPO, 'compute', 'sweep', 'verify_pairs.py'), path, str(p), str(C)], capture_output=True, text=True)
    return a.returncode == 0 and b.returncode == 0, a.stdout.strip().split('\n')[0], b.stdout.strip().split('\n')[0]


def analyse(out, p, C, kind, tag, path, T2, T3, ref):
    subprocess.run(['nice', '-n', '19', 'python3', os.path.join(HERE, 'analyse.py'), out, str(p), str(C), kind, tag, path,
                    str(T2), str(T3), '1', json.dumps(ref) if ref else '-'], check=True)


def main():
    genlog, out, p, nctrl, T2, T3 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
    os.makedirs(WIT, exist_ok=True)
    recs = [json.loads(l) for l in open(genlog)]
    recs = [r for r in recs if r['p'] == p and r['cost'] == 0]
    if not recs: print('no A-sets at', p); return
    C = recs[0]['C']; seedrel = recs[0]['seed']; seedtag = os.path.basename(seedrel)
    ref = dict(deg=3, coef=REF[seedtag]) if seedtag in REF else None
    sizes = []
    vlog = open(os.path.join(HERE, '..', 'out', 'verify.log'), 'a')
    for r in recs:
        src = os.path.join(REPO, r['file'])
        name = 'p%d_C%d_f%g_r%d%s.txt' % (p, r['C'], r['f'], r['r'], '_fb' if r.get('forbid') else '')
        dst = os.path.join(WIT, name)
        ok, va, vb = verify(src, p, r['C'])
        vlog.write('%s verify.py: %s | verify_pairs.py: %s | %s\n' % (name, va, vb, 'OK' if ok else 'FAIL')); vlog.flush()
        if not ok: print('VERIFY FAIL', name); continue
        with open(dst, 'w') as fh:
            fh.write('# PG(2,%d) (1..%d)-set, size %d, plain local search seeded from %s, f=%g, forbid=%s, overlap with seed %d\n'
                     % (p, r['C'], r['s'], seedtag, r['f'], r.get('forbid'), r['overlap_seed']))
            fh.write(open(src).read())
        sizes.append(r['s'])
        analyse(out, p, C, 'A', name.replace('.txt', '') + '|ov%d' % r['overlap_seed'], dst, T2, T3, ref)
    s = int(np.median(sizes))
    rng = np.random.default_rng(52000 + p)
    tmp = os.path.join(os.environ.get('W52_TMP', '.'), 'ctrl_%d' % p); os.makedirs(tmp, exist_ok=True)
    P = all_points(p)
    for k in range(nctrl):
        U = P[rng.choice(len(P), s, replace=False)]
        fu = os.path.join(tmp, 'U%d.txt' % k); np.savetxt(fu, U, fmt='%d')
        analyse(out, p, C, 'U', 'U%d' % k, fu, T2, T3, ref)
        Kset = capped_random(p, s, C, rng)
        if Kset is not None:
            fk = os.path.join(tmp, 'K%d.txt' % k); np.savetxt(fk, Kset, fmt='%d')
            analyse(out, p, C, 'K', 'K%d' % k, fk, T2, T3, ref)
    analyse(out, p, C, 'W', seedtag, os.path.join(REPO, seedrel), T2, T3, ref)


if __name__ == '__main__':
    main()
