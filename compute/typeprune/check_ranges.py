r"""Independent check of a t4-dependent type pruning (stdlib; runs verify_l2bbK.py on every certificate).
Plan line: "k-s  v1v2v3:R ..." (R = t4 values, a-b ranges). For a spectrum t let K'(t4) = {types with t4 in R} and
U = T(k,s) \ K'(t4). Claim: every minimal S of case (k,s) with spectrum t has a k-point of a type in K'(t4) (if
K'(t4) is empty: no such S). Checked: for every spectrum t (standard equations, 4 t4 <= k s, enumerated here) there is
a certificate certs/<k>-<s>_<U>_t<t4>.json.gz with ktypes = U and this t, accepted by the exact verifier.
Consequence (NOTE.md §6): the items of type tau may carry the constraint t4 in R_tau.
usage: python3 check_ranges.py plan_t4.txt [case]"""
import sys, os, gzip, json, subprocess, tempfile
D = os.path.dirname(os.path.abspath(__file__)); p, N = 13, 183
def rng(w):
    out = set()
    for part in filter(None, w.split(',')):
        a, b = (part.split('-') + [part])[:2]; out |= set(range(int(a), int(b)+1))
    return out
allok = True
for line in open(sys.argv[1]):
    if line.startswith('#') or not line.strip(): continue
    case, *ws = line.split()
    if len(sys.argv) > 2 and case != sys.argv[2]: continue
    k, s = map(int, case.split('-'))
    plan = {tuple(int(c) for c in w.split(':')[0]): rng(w.split(':')[1]) for w in ws}
    types = sorted((14 - k - v2 - v3, v2, v3) for v3 in range(15) for v2 in range(15)
                   if v2 + 2*v3 == s - 1 - 3*k and 14 - k - v2 - v3 >= 1)
    assert sorted(plan) == types, (case, types)
    spectra = [(N-t2-t3-t4, t2, t3, t4) for t4 in range(N+1) for t3 in range(N+1) for t2 in range(N+1)
               if N-t2-t3-t4 >= 0 and (N-t2-t3-t4) + 2*t2 + 3*t3 + 4*t4 == (p+1)*s and 2*t2 + 6*t3 + 12*t4 == s*(s-1) and 4*t4 <= k*s]
    assert len({t[3] for t in spectra}) == len(spectra)
    bad = []
    for t in spectra:
        U = [a for a in types if t[3] not in plan[a]]
        if not U: continue
        f = f'{D}/certs/{k}-{s}_{"-".join("".join(map(str, a)) for a in U)}_t{t[3]}.json.gz'
        if not os.path.exists(f): bad.append((t[3], 'missing')); continue
        with tempfile.NamedTemporaryFile('wb', suffix='.json', delete=False) as tmp: tmp.write(gzip.open(f).read())
        J = json.load(open(tmp.name))
        ok = (J['p'], J['k'], J['s'], tuple(J['t'])) == (p, k, s, t) and not J.get('lemmas') and not J.get('split') \
            and sorted(tuple(a) for a in J['ktypes']) == U
        v = subprocess.run([sys.executable, f'{D}/verify_l2bbK.py', tmp.name], capture_output=True, text=True); os.unlink(tmp.name)
        ok = ok and v.returncode == 0 and v.stdout.strip().splitlines()[-1] == f'CASE IMPOSSIBLE (k,s,t4) = {(k, s, t[3])}'
        if not ok: bad.append((t[3], 'verify'))
    print(f'{case}: {len(spectra)} spectra t4={spectra[0][3]}..{spectra[-1][3]}; plan ' +
          ' '.join(f'{"".join(map(str, a))}:{sorted(plan[a])}' for a in types) + (' -> PLAN VERIFIED' if not bad else f' -> NOT VERIFIED {bad}'), flush=True)
    allok &= not bad
print('ALL PLANS VERIFIED' if allok else 'SOME PLAN FAILED')
