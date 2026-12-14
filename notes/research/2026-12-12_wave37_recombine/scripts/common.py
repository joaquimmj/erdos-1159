"""Shared helpers for the wave-37 recombination scripts.

Point sets: prime p from homogeneous-coordinate text files; q = 9, 27 from the wave-30 index lists.
Field arithmetic for q = 9, 27 reuses the wave-30 toolkit (imported by relative path)."""
import os, sys, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.normpath(os.path.join(HERE, '..', '..'))          # notes/research
REPO = os.path.normpath(os.path.join(RES, '..', '..'))
sys.path.insert(0, os.path.join(RES, '2026-12-12_wave30_closure', 'scripts'))
import pg as _pg  # noqa: E402

_CACHE = {}


def plane(q):
    if q not in _CACHE:
        _CACHE[q] = _pg.PG(q)
    return _CACHE[q]


def load_coords(path, q):
    G = plane(q)
    return _pg.read_coords(path, G)


def load_index_set(name, i):
    q = {'q9': 9, 'q27': 27}[name]
    d = json.load(open(os.path.join(RES, '2026-12-12_wave30_closure', 'data', f'sets_{name}.json')))
    return q, sorted(d[i])


def witnesses(maxper=2, cap=None):
    """(label, q, S) for prime witnesses in the repo (results/ and wave-16 cap-5 data) and char-3 sets."""
    out = []
    for f, q in [('q7_cap4.txt', 7), ('q11_cap4.txt', 11), ('q13_cap5.txt', 13), ('q17_cap5.txt', 17), ('q19_cap5.txt', 19)]:
        out.append((f[:-4], q, load_coords(os.path.join(REPO, 'results', f), q)))
    W = os.path.join(RES, '2026-12-10_wave16_nearcube_ratio_cap5data', 'W16-cap5data', 'wit')
    seen = {}
    for f in sorted(os.listdir(W)):
        q = int(f.split('_')[1])
        if q not in (11, 13, 17, 19, 23, 29, 31):
            continue
        seen[q] = seen.get(q, 0) + 1
        if seen[q] > maxper:
            continue
        out.append((f[:-4], q, load_coords(os.path.join(W, f), q)))
    for i in range(3):
        q, S = load_index_set('q9', i)
        out.append((f'q9_set{i}', q, S))
    q, S = load_index_set('q27', 0)
    out.append(('q27_54set', q, S))
    return out


def loads(q, S):
    return plane(q).loads(S)
