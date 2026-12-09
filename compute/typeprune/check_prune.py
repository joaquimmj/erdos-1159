r"""Independent check of a type pruning (stdlib only; runs the exact verifier verify_l2bbK.py on every certificate).
Claim checked for case (k, s) and kept types K' (P0 types (v1,v2,v3) of the all-t4 split, compute/allt4/mkcase.py):
every minimal cap-4 blocking set S of PG(2,13) in case (k, s) has a point P0 with v4(P0) = k whose type is in K'.
Reasoning (NOTE.md §2): S has a spectrum t = (t1..t4) with t_i >= 0, sum t = 183, sum i t_i = 14 s,
sum i(i-1) t_i = s(s-1), and 4 t4 = sum_{P in S} v4(P) <= k s. This script enumerates all such t itself and, for each,
requires a certificate file certs/<k>-<s>_<tag>_t<t4>.json.gz with ktypes = U := (all P0 types) \ K' that the verifier
accepts with 'CASE IMPOSSIBLE (k,s,t4) = (k, s, t4)', i.e. no S with spectrum t has all its k-points of types in U.
usage: python3 check_prune.py k s "v1,v2,v3;..."(kept)"""
import sys, os, gzip, json, subprocess, tempfile
D = os.path.dirname(os.path.abspath(__file__))
k, s = int(sys.argv[1]), int(sys.argv[2])
keep = sorted(tuple(int(a) for a in w.split(',')) for w in sys.argv[3].split(';'))
p, N = 13, 183
types = sorted((14 - k - v2 - v3, v2, v3) for v3 in range(15) for v2 in range(15)
               if v2 + 2*v3 == s - 1 - 3*k and 14 - k - v2 - v3 >= 1)
assert all(a in types for a in keep)
U = [a for a in types if a not in keep]
tag = '-'.join(''.join(map(str, a)) for a in U)
spectra = []
for t4 in range(N+1):
    for t3 in range(N+1):
        for t2 in range(N+1):
            t1 = N - t2 - t3 - t4
            if t1 < 0: break
            if t1 + 2*t2 + 3*t3 + 4*t4 == (p+1)*s and 2*t2 + 6*t3 + 12*t4 == s*(s-1) and 4*t4 <= k*s:
                spectra.append((t1, t2, t3, t4))
assert len({t[3] for t in spectra}) == len(spectra)   # t4 determines t (the l2bbK setup relies on it)
bad = []
for t in spectra:
    f = f'{D}/certs/{k}-{s}_{tag}_t{t[3]}.json.gz'
    if not os.path.exists(f): bad.append((t, 'missing')); continue
    with tempfile.NamedTemporaryFile('wb', suffix='.json', delete=False) as tmp: tmp.write(gzip.open(f).read())
    J = json.load(open(tmp.name))
    ok = J['k'] == k and J['s'] == s and tuple(J['t']) == t and J['p'] == p and not J.get('lemmas') and not J.get('split') \
        and sorted(tuple(a) for a in J['ktypes']) == U
    v = subprocess.run([sys.executable, f'{D}/verify_l2bbK.py', tmp.name], capture_output=True, text=True)
    os.unlink(tmp.name)
    ok = ok and v.returncode == 0 and v.stdout.strip().splitlines()[-1] == f'CASE IMPOSSIBLE (k,s,t4) = {(k, s, t[3])}'
    print(t, 'OK' if ok else 'FAIL', v.stdout.strip().splitlines()[0][-140:] if v.stdout.strip() else v.stderr[-200:], flush=True)
    if not ok: bad.append((t, 'verify'))
print(f'case {k}-{s}: types {types}; kept {keep}; excluded-for-all-k-points U = {U}; {len(spectra)} spectra (t4 = '
      f'{spectra[0][3]}..{spectra[-1][3]})' if spectra else 'no spectra')
print('PRUNING VERIFIED' if not bad and spectra else f'NOT VERIFIED {bad}')
