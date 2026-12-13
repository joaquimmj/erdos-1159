"""Scan the repository for point-set witness files over prime fields, verify them (checker A loads),
keep the (1..C)-sets, deduplicate, and write a manifest (path, p, C, |S|, sha of the sorted index list).

usage: python3 collect.py REPO_ROOT OUT_MANIFEST [pmin pmax]
"""
import os, re, sys, hashlib, json
import numpy as np
from pg import Field, Plane, loads_A, is_prime

ROOT = sys.argv[1]; OUT = sys.argv[2]
PMIN = int(sys.argv[3]) if len(sys.argv) > 3 else 11
PMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 600

PREG = [r'p(\d+)_K\d+', r'PG2_(\d+)_cap', r'cap\d_PG2_(\d+)', r'q(\d+)_cap', r'(?:^|/)m[sfe]?_(\d+)_',
        r'_p(\d+)[_.]', r'(?:^|/)p(\d+)[_.]', r'(?:^|_)(\d+)_K\d', r'PG2_(\d+)']
HREG = re.compile(r'PG\(2,\s*(\d+)\)')
TRI = re.compile(r'^\s*(\d+)[ ,\t]+(\d+)[ ,\t]+(\d+)\s*$')
CTRI = re.compile(r'(\d+),(\d+),(\d+)')


def guess_p(path, head):
    name = os.path.basename(path)
    for rg in PREG:
        m = re.search(rg, name)
        if m:
            return int(m.group(1))
    m = HREG.search(head)
    if m:
        return int(m.group(1))
    return None


def parse(path):
    pts = []
    with open(path, errors='ignore') as fh:
        txt = fh.read()
    head = txt[:400]
    for line in txt.splitlines():
        if line.startswith('c points'):
            pts += [tuple(map(int, t)) for t in CTRI.findall(line)]
            continue
        m = TRI.match(line)
        if m:
            pts.append(tuple(map(int, m.groups())))
    return head, pts


def main():
    planes = {}
    seen = {}
    rows = []
    skip_dirs = ('/.git', '/pg13_final', '/out', '/zenodo')
    for dp, dn, fn in os.walk(ROOT):
        if any(s in dp for s in skip_dirs):
            continue
        for f in fn:
            if not f.endswith('.txt'):
                continue
            path = os.path.join(dp, f)
            if os.path.getsize(path) > 3_000_000:
                continue
            head, pts = parse(path)
            if len(pts) < 10:
                continue
            p = guess_p(path, head)
            if p is None or not is_prime(p) or p < PMIN or p > PMAX:
                continue
            P = np.array(pts, dtype=np.int64)
            if P.max() >= p or (P == 0).all(1).any():
                continue
            if p not in planes:
                planes[p] = Plane(Field(p))
            PL = planes[p]
            idx = np.unique(PL.canon(P))
            ld = loads_A(PL, idx)
            if ld.min() < 1:
                continue
            C = int(ld.max())
            h = hashlib.sha1(idx.tobytes()).hexdigest()[:16]
            rel = os.path.relpath(path, ROOT)
            if h in seen:
                seen[h]['dups'].append(rel)
                continue
            row = dict(path=rel, p=p, C=C, s=int(len(idx)), sha=h, dups=[])
            seen[h] = row; rows.append(row)
            print(p, C, len(idx), rel, flush=True)
    with open(OUT, 'w') as fh:
        json.dump(rows, fh, indent=0)


if __name__ == '__main__':
    main()
