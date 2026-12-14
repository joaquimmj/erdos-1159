"""write a witness file from a singerk.py JSON record: python3 mkwit.py '<json line>' outfile"""
import sys, json, subprocess, os
W = os.path.dirname(os.path.abspath(__file__))
r = json.loads(sys.argv[1]); p = r['p']
abc = json.load(open(f'{W}/D/abc{p}.json'))
res = sorted({t for o in r['best_res'] for t in o})
out = subprocess.run([f'{W}/expand', str(p), *map(str, abc), str(r['m']), *map(str, res)], capture_output=True, text=True, check=True).stdout
with open(sys.argv[2], 'w') as f:
    f.write(f"# PG(2,{p}) cap {r['best']} union of {r['k']} orbits of singer:{r['d']}:{r['f']} (residues mod m={r['m']}: {r['best_res']}); |S|={r['best_size']}\n")
    f.write(f"# point i = x^i in F_p[x]/(x^3 - c x^2 - b x - a), (a,b,c)={abc}; coordinates = coefficients of 1, x, x^2\n")
    f.write(out)
