"""Print the memo tables from ../out/*.jsonl."""
import json, os, glob
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'out')


def rows(fn):
    return [json.loads(l) for l in open(fn) if l.strip().startswith('{')]


def f(x, d=2):
    return '-' if x is None else (f'{x:.{d}f}' if isinstance(x, float) else str(x))


print('## A: annealed planar near-STS (W4 objective), m = p')
print('| p | seed | D (objective) | D/m | defect frac | max on a cubic | n*kappa | G/n^4 |')
print('|---|---|---|---|---|---|---|---|')
for fn in ['expA_part1.jsonl', 'expA.jsonl']:
    if os.path.exists(f'{O}/{fn}'):
        for d in rows(f'{O}/{fn}'):
            print(f"| {d['p']} | {d['seed']} | {f(d['best'],0)} | {d['best']/d['m']:.2f} | {d['defect']:.3f} | "
                  f"{d['maxcubic']}/{d['n']} | {f(d['n_kappa'])} | {d['G_n4']:.4f} |")
print('\n## B: residual of a full smooth cubic, annealing the (1..4) violation of E u R')
print('| p | curve (a,b) | abs E | rho | uncovered lines | overfull | defect (any 3-line) | defect (1-secant 3-lines) | n*kappa | G/n^4 |')
print('|---|---|---|---|---|---|---|---|---|---|')
for d in rows(f'{O}/expB.jsonl'):
    print(f"| {d['p']} | ({d['a']},{d['b']}) | {d['absE']} | {d['n']} | {d['uncovered']} | {d['over']} | "
          f"{d['defect']:.3f} | {d['defect_1sec']:.3f} | {f(d['n_kappa'])} | {d['G_n4']:.4f} |")
if os.path.exists(f'{O}/expC1.jsonl'):
    print('\n## C1: annealed planar near-STS at larger p, m = p')
    print('| p | D/m | uncovered pair frac | max load | max on a cubic | n*kappa | G/n^4 | secs |')
    print('|---|---|---|---|---|---|---|---|')
    for d in rows(f'{O}/expC1.jsonl'):
        print(f"| {d['p']} | {d['D_over_m']:.2f} | {d['uncovered_frac']:.3f} | {d['maxload']} | {d['maxcubic']}/{d['n']} | "
              f"{d['n_kappa']:.2f} | {d['G_over_n4']:.5f} | {d['secs']} |")
print('\n## C2: E(F_101), y^2 = x^3 + x + 1, with a fraction eta of points replaced at random')
print('| eta | n | uncovered pair frac | max load | n*kappa | G/n^4 |')
print('|---|---|---|---|---|---|')
for d in rows(f'{O}/expC2.jsonl'):
    print(f"| {d['eta']} | {d['n']} | {d['uncovered_frac']:.3f} | {d['maxload']} | {d['n_kappa']:.2f} | {d['G_over_n4']:.4f} |")
