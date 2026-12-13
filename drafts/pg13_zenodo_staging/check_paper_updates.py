#!/usr/bin/env python3
"""Check compute/pg13_final/zenodo/paper_updates.tex against the current paper and write patched copies.

usage (repository root):  python3 -I compute/pg13_final/zenodo/check_paper_updates.py
Every OLD block must occur exactly once in its file (edits applied in order).  Patched copies of the whole paper
directory are written to compute/pg13_final/zenodo/staging/paper_patched/; paper/pg13 is not modified.
"""
import os, re, shutil, sys

Z = 'compute/pg13_final/zenodo'
SRC = 'paper/pg13'
DST = os.path.join(Z, 'staging', 'paper_patched')

def edits(text):
    pat = re.compile(r'^%%% EDIT (\S+) file=(\S+).*?\n%%% OLD\n(.*?)\n%%% NEW\n(.*?)\n%%% END$', re.S | re.M)
    return pat.findall(text)

def main():
    ed = edits(open(os.path.join(Z, 'paper_updates.tex'), encoding='utf-8').read())
    files = {}
    bad = 0
    for eid, fn, old, new in ed:
        if fn not in files:
            files[fn] = open(os.path.join(SRC, fn), encoding='utf-8').read()
        n = files[fn].count(old)
        print(f'EDIT {eid:4s} {fn:28s} occurrences={n} {"OK" if n == 1 else "FAIL"}')
        if n != 1:
            bad += 1
            continue
        files[fn] = files[fn].replace(old, new)
    if os.path.isdir(DST):
        shutil.rmtree(DST)
    shutil.copytree(SRC, DST, ignore=shutil.ignore_patterns('*.aux', '*.log', '*.out', '*.toc', 'review_*.md',
                                                             'FIXLOG.md', 'OUTLINE.md'))
    for fn, t in files.items():
        open(os.path.join(DST, fn), 'w', encoding='utf-8').write(t)
    print(f'PAPER-UPDATES {len(ed)} edits, {bad} failed; patched copy in {DST}')
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main())
