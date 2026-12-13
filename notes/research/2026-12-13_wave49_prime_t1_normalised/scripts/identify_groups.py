"""Identify which candidate groups (compute/lsinv/groups.py specs) leave each stored witness invariant.
usage: python3 identify_groups.py LSINV_DIR  -> prints one line per witness."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, 'compute', 'lsinv'))
import groups

SW = os.path.join(REPO, 'notes/research/2026-12-11_sweep_p41_151/witnesses')
KC = os.path.join(REPO, 'notes/research/2026-12-12_wave24_kcensus/witnesses')


def witnesses():
    L = []
    for p in [59, 71, 73, 83, 89, 97, 101, 103, 107, 109, 113, 137, 139]:
        L.append((p, os.path.join(SW, 'p%d_K7.txt' % p), 7))
    for p in [151, 157, 167, 179, 181, 193]:
        L.append((p, os.path.join(KC, 'p%d_K8_kr_3.txt' % p), 8))
    return L


def norm(v, p):
    for t in (v[2], v[1], v[0]):
        if t % p:
            it = pow(t, p - 2, p)
            return tuple(x * it % p for x in v)


def read(path, p):
    S = set()
    for ln in open(path):
        ln = ln.split()
        if len(ln) >= 3 and not ln[0].startswith('#'):
            S.add(norm(tuple(int(t) % p for t in ln[:3]), p))
    return S


def invariant(S, gens, p):
    for g in gens:
        for v in S:
            w = norm(tuple(sum(g[i][j] * v[j] for j in range(3)) % p for i in range(3)), p)
            if w not in S:
                return False
    return True


if __name__ == '__main__':
    for p, path, K in witnesses():
        S = read(path, p)
        hits = []
        for spec in groups.candidate_specs(p, K):
            try:
                g = groups.gens_for(spec, p)
            except Exception:
                continue
            if invariant(S, g, p):
                hits.append(spec)
        print(p, len(S), os.path.basename(path), ' '.join(hits) if hits else 'NONE(with these specs/charts)', flush=True)
