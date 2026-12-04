"""Combine exact results: verify_out_p{p}.txt (level-1 Farkas, verify_certs.py) and every cert_l2_p{p}_*.json
re-checked now by verify_l2.py (level 2). Hand proof hand_p19_k9_s36.py is listed separately (also has an l2 cert).
usage: python3 final_status.py p"""
import sys, re, glob, json, subprocess
p = int(sys.argv[1])
out = open(f'verify_out_p{p}.txt').read()
alive = {(int(k), int(s)): [int(x) for x in t4.split(',')] for k, s, t4 in re.findall(r'k=(\d+) s=(\d+): open, t4 in \[([\d, ]+)\]', out)}
ncases = int(re.search(r'remain open of (\d+)', out).group(1))
for f in sorted(glob.glob(f'cert_l2_p{p}_*.json')):
    D = json.load(open(f)); r = subprocess.run(['python3', 'verify_l2.py', f], capture_output=True, text=True)
    ok = r.returncode == 0 and 'case impossible' in r.stdout
    print(f'{f}: {"VERIFIED" if ok else "FAILED"} k={D["k"]} s={D["s"]} t4={D["t"][3]}')
    if ok and D['t'][3] in alive.get((D['k'], D['s']), []): alive[(D['k'], D['s'])].remove(D['t'][3])
alive = {c: v for c, v in alive.items() if v}
for (k, s), v in sorted(alive.items(), key=lambda c: (c[0][1], c[0][0])): print(f'k={k} s={s}: open, t4 in {v}')
ss = sorted({s for _, s in alive})
print(f'p={p}: {len(alive)} of {ncases} cases open; minimal cap-4 blocking set size in [{ss[0]}, {ss[-1]}], open sizes {ss}; Blokhuis bound {3*(p+1)//2}')
