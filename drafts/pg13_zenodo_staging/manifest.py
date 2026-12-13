#!/usr/bin/env python3
"""Manifests for the Zenodo record of c(PG(2,13)) = 5 (standard library only).

usage:  python3 -I manifest.py OUTDIR            write MANIFEST.tsv, CITED_PATHS.tsv, SHA256SUMS in OUTDIR
        python3 -I manifest.py --check OUTDIR    recompute MANIFEST.tsv from the bundles and compare

MANIFEST.tsv     bundle, path inside the bundle, bytes, sha256 -- one line per regular file of every tar bundle.
CITED_PATHS.tsv  every \\path{...} of the paper sources (read from pg13-paper-src.tar.gz), with the files of
                 erdos-1159-src.tar.gz it resolves to: 'file' (exact path), 'dir' (directory prefix), 'suffix' (a
                 relative name that matches exactly one file name ending), 'ambiguous' (several), 'pattern' (contains
                 <...> or *), 'external' (not a file of the repository).
SHA256SUMS       sha256 of every other file in OUTDIR (sha256sum -c format).
"""
import hashlib, io, os, re, sys, tarfile

BUNDLES = ['pg13-paper-src.tar.gz', 'erdos-1159-src.tar.gz', 'pg13-hardening.tar.gz',
           'pg13-proofs-B825P.tar', 'pg13-proofs-T4.tar', 'pg13-proofs-SAMPLE.tar']
OWN = {'MANIFEST.tsv', 'CITED_PATHS.tsv', 'SHA256SUMS'}


def sha_stream(f):
    h = hashlib.sha256(); n = 0
    for b in iter(lambda: f.read(1 << 20), b''):
        h.update(b); n += len(b)
    return h.hexdigest(), n


def members(path):
    with tarfile.open(path, 'r:*') as t:
        for m in t:
            if m.isfile():
                h, n = sha_stream(t.extractfile(m))
                yield m.name, n, h


def manifest_lines(out):
    lines = []
    for b in BUNDLES:
        p = os.path.join(out, b)
        if not os.path.exists(p):
            continue
        for name, n, h in members(p):
            lines.append(f'{b}\t{name}\t{n}\t{h}\n')
    return lines


def cited(out):
    tex = []
    with tarfile.open(os.path.join(out, 'pg13-paper-src.tar.gz'), 'r:*') as t:
        for m in t:
            if m.isfile() and m.name.endswith('.tex'):
                tex.append(t.extractfile(m).read().decode('utf-8'))
    toks = sorted(set(re.findall(r'\\path\{([^}]*)\}', '\n'.join(tex))))
    src = [n for n, _, _ in members(os.path.join(out, 'erdos-1159-src.tar.gz'))]
    rel = [n.split('/', 1)[1] for n in src]
    rows = []
    for tok in toks:
        t = tok.strip()
        if re.search(r'[<>*]', t):
            st, hits = 'pattern', []
        elif t in rel:
            st, hits = 'file', [t]
        elif any(r.startswith(t.rstrip('/') + '/') for r in rel):
            hits = [r for r in rel if r.startswith(t.rstrip('/') + '/')]
            st = 'dir'
        else:
            first = t.split()[0] if t.split() else t
            hits = [r for r in rel if r == first or r.endswith('/' + first.rstrip('/'))
                    or r.startswith(first.rstrip('/') + '/') or ('/' + first.rstrip('/') + '/') in ('/' + r)]
            st = 'external' if not hits else ('suffix' if len(hits) == 1 else 'ambiguous')
        shown = ','.join(hits[:5]) + (f',...(+{len(hits) - 5})' if len(hits) > 5 else '')
        rows.append(f'{tok}\t{st}\t{len(hits)}\t{shown}\n')
    return rows


def main(a):
    check = a[0] == '--check'
    out = a[-1]
    lines = manifest_lines(out)
    if check:
        old = open(os.path.join(out, 'MANIFEST.tsv')).readlines()[1:]
        ok = old == lines
        print(f'MANIFEST-CHECK {"OK" if ok else "MISMATCH"} {len(lines)} files')
        return 0 if ok else 1
    with open(os.path.join(out, 'MANIFEST.tsv'), 'w') as f:
        f.write('bundle\tpath\tbytes\tsha256\n'); f.writelines(lines)
    rows = cited(out)
    with open(os.path.join(out, 'CITED_PATHS.tsv'), 'w') as f:
        f.write('cited\tstatus\tn_files\tfiles (first 5; sha256 in MANIFEST.tsv)\n'); f.writelines(rows)
    sums = []
    for n in sorted(os.listdir(out)):
        p = os.path.join(out, n)
        if n in OWN or not os.path.isfile(p):
            continue
        with open(p, 'rb') as f:
            sums.append(f'{sha_stream(f)[0]}  {n}\n')
    with open(os.path.join(out, 'SHA256SUMS'), 'w') as f:
        f.writelines(sums)
    from collections import Counter
    c = Counter(r.split('\t')[1] for r in rows)
    print(f'MANIFEST {len(lines)} files in {sum(os.path.exists(os.path.join(out, b)) for b in BUNDLES)} bundles; '
          f'CITED {len(rows)} paths: ' + ' '.join(f'{k}={v}' for k, v in sorted(c.items())) +
          f'; SHA256SUMS {len(sums)} files')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
