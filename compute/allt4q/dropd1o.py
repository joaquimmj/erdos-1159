#!/usr/bin/env python3
"""Drop rule D1o (and optionally R11d) on the item list of the all-t4 split with kept P0 types (mkcaseq.py): rule D1 of
dropd1.py with the lexicographic order on Z replaced by a pinned total order ("key") per t, chosen to drop more items.
usage (repo root): python3 compute/allt4q/dropd1o.py k s [--r11d] [--idx | --dropped] [--rows FILE]
  Reads the rows of `mkcaseq.py k s` (or FILE, same format) and prints the rows that are KEPT, verbatim (original idx,
  same order); a summary goes to stderr. --r11d also drops by R11d (dropd1.py §4). --idx prints the kept indices as
  ranges a-b (the todo.txt format of compute/xcc/run.sh); --dropped prints the dropped indices, one per line.
  python3 compute/allt4q/dropd1o.py --table      the pinned key table d1o_keys.tsv as loaded (t, rank, Z, DROP/keep)
  python3 compute/allt4q/dropd1o.py --build      the key table rebuilt by build_key (must equal d1o_keys.tsv)
  python3 compute/allt4q/dropd1o.py --sha        sha256/16 of this file and of d1o_keys.tsv
mkcaseq.py, its output and the items.sha of the case dirs are unchanged: a kept row keeps its idx and its CNF.

NOTE
====
Notation: dropd1.py (docstring §§1-4), NOTE.md here, ENCODING.md §5, §12. p = 13, reps = {3, 2, 4}.

1. Setting (as dropd1.py §1). S a minimal cap-4 blocking set of case (k, s), P0 ∈ S with v4(P0) = k of a kept type
   (coverage (a)), F* the lex-leader frame of Lemma 2.3 (../harditems/NOTE.md §2). N(F*) = the normal forms built from
   F* with an ordering (Q1, R) of S ∩ L1 \\ {P0} giving t ∈ reps (R4) and any tangent M1 at Q1. N(F*) is finite and
   non-empty; all its elements have the same pencil τ and the same t, and each N lies in the item (type, τ, t, Z(N)) and
   satisfies its CNF (genh --clsvec --drop pt by Lemma 2.3; hence also the direct CNF of compute/xcc §2).

2. Lemma R8g (dropd1.py §2, quoted, not changed). For N ∈ N(F*), an admissible ordering (q, r) of two of {0, 1, t}
   ((w - q)/(r - q) = t, w the third; dropd1.orderings) and e ∈ F_p such that the line ℓ_e through (1,0,q) and (1,1,e) is
   a tangent of S, h(x,y,z) = (x, y, (z - qx - (e - q)y)/(r - q)) maps N to an element of N(F*) with
   Z' = zimg(Z, e, q, r) = sorted((Z - e)/(r - q)) (dropd1.zimg). The proof in dropd1.py §2 uses only that h fixes every
   line through P0 and normalises (Q1, R, M1) = preimages of (1,0,0), (1,0,1), {z = 0}; it never uses that N is lexmin.
   Also (dropd1.py §3): every tangent at (1,0,q) is some ℓ_e with e ∉ Z, distinct tangents give distinct e, and
   (1,0,q) has at least m = max(1, 2p + 1 - s) tangents (minimality; Blokhuis-Brouwer 1986 for m ≥ 2).

3. Rule D1o. Data: for each t ∈ reps a key K_t, an injective map from the 3-subsets of {1..p-1} to the integers (any
   total order), depending only on (p, t). For p = 13 the keys are the pinned table d1o_keys.tsv (sha KEYS_SHA16 below,
   checked on load; columns t, K_t(Z), Z, and the m = 1 verdict for information only -- the rule never reads it).
   Rule: drop the item (τ, t, Z) if for some admissible (q, r)
       #{e ∈ F_p \\ Z : K_t(zimg(Z, e, q, r)) ≥ K_t(Z)} < m.
   Theorem. For every S, P0, F* as in §1 some N* ∈ N(F*) lies in an item that is not dropped.
   Proof. Let N* ∈ N(F*) have minimal K_t(Z(N*)) (it exists: N(F*) is finite and non-empty, all of it has the same t,
   so the same K_t applies); Z = Z(N*). Fix an admissible (q, r). (1,0,q) ∈ S has ≥ m tangents; each is ℓ_e for some
   e ∈ F_p \\ Z, distinct tangents give distinct e, and by R8g each gives an element of N(F*) with
   Z' = zimg(Z, e, q, r), so K_t(Z') ≥ K_t(Z) by minimality. Hence the count is ≥ m for every admissible (q, r) and the
   item of N* is kept. ∎
   This is dropd1.py §3 with "lexmin Z" replaced by "K_t-min Z": D1 used only that lex is a total order on the Z of
   N(F*); D1 is the case K_t = lex. Soundness holds for ANY permutation K_t; the construction of §5 only has to
   deliver a permutation, and the drop decision is recomputed from the key at run time.
   Coverage. As for D1 (dropd1.py §3): the kept item of N* satisfies R4, --clsvec (frame unchanged), the type pruning,
   --drop pt, and the direct CNF of compute/xcc §2. So UNSAT of every KEPT item excludes the case, in both routes.
   D1o changes no CNF and no row.
   Combination with R11d (dropd1.py §4): R11d holds for every element of N(F*) (it uses only that F* is the leader:
   cls(L1) = cls(t) against cls(L2) = cls(Z), unchanged by R8g maps), so in particular for N*; D1o + R11d is sound.
   MUST NOT be combined: any rule that assumes N* minimal for a DIFFERENT order on N(F*) -- e.g. the union of the drop
   set of D1o with that of another key, or the --elz clause (R8, ENCODING.md §12.6, lex-minimality of Z under the
   tangents at Q1). The union of the drop sets of two different keys is not sound in general. Exception by inclusion
   only: for m = 1 (s ≥ 26, all open cases) every D1 drop is a D1o drop (asserted in test_dropd1o.py), so
   "D1 or D1o" = D1o there; accept.py --drop d1o computes the drop set from this file alone. Neither route uses --elz.
   Dependence on m: s ≥ 26 gives m = 1 (minimality only). At s = 25 m = 2 (Blokhuis-Brouwer); the keys stay valid
   (any key is), D1 ⊆ D1o is then not guaranteed.

4. Rule R11d: dropd1.py §4 (dropd1.r11d_drop, used unchanged).

5. The keys for p = 13 (build_key; the pinned table equals its output, test_dropd1o.py). Peeling: R := all 220 Z.
   (i) the D1-lex-dropped Z are removed first, in decreasing lex order (asserted removable); (ii) repeatedly, among the
   removable Z (some admissible (q, r) has fewer than m candidates in removed ∪ {Z}) one of least cost (the number of
   currently removable Y that would stop being removable; ties lex largest) is removed. Key: the never-removed Z first
   (lex order), then the removed Z in reverse removal order. With m = 1 the rule then drops exactly the removed Z:
   t = 3: 0 of 220 (only ordering (0,1), and e = 0 gives Z' = Z); t = 2: 80 of 220 (D1: 8; 80 is the maximum, the
   only non-trivial ordering gives an involution and the drop sets are the independent sets of a bipartite 80 + 80
   graph); t = 4: 120 of 220 (D1: 32; not proven optimal).

6. Counts (m = 1; kept rows: D1 / D1o / D1o + R11d):
     7-26 137,280: 128,960 / 95,680 / 95,440     7-27 258,720: 243,040 / 180,320 / 179,960
     7-28  40,920:  38,440 / 28,520 / 28,280     8-28  48,840:  45,880 /  34,040 /  33,920
     8-29  75,240:  70,680 / 52,440 / 52,080     8-30  56,100:  52,700 /  39,100 /  39,100
     8-31  20,460:  19,220 / 14,260 / 14,140     9-30  12,540:  11,780 /   8,740 /   8,620
     9-31  20,460:  19,220 / 14,260 / 14,260     9-32   7,920:   7,440 /   5,520 /   5,520
     10-32  1,980:   1,860 /  1,380 /  1,380     10-33  1,980:   1,860 /   1,380 /   1,380
   Review (2 independent refuters, 2026-12-09): sound, with the restrictions of §3 (one pinned key; no union with
   another key's drops; never with --elz; acceptance logs the sha of this file and of the key table).
   Tests: test_dropd1o.py (ALL TESTS PASSED).
"""
import hashlib, itertools, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D); sys.path.insert(0, os.path.join(D, '..', 'harditems'))
import dropd1 as d1

KEYS_PATH = os.path.join(D, 'd1o_keys.tsv')
KEYS_SHA16 = '17a251b6c22c0e3d'      # sha256/16 of d1o_keys.tsv (the p = 13 keys)


def sha16(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16]


def zsets(p):
    return list(itertools.combinations(range(1, p), 3))


def reps(p):
    from genh import t_classes
    return [min(o) for o in t_classes(p)]


def m_of(p, s, bb=True):
    return max(1, 2 * p + 1 - s) if bb else 1


def cand(p, t, Z):
    """for each admissible ordering (q, r): the list over e in F_p minus Z of zimg(Z, e, q, r)"""
    return [[d1.zimg(Z, e, q, r, p) for e in range(p) if e not in Z] for q, r in d1.orderings(t, p)]


def build_key(p, t, m=1):
    """dict Z -> key (0 = smallest), the peeling construction of §5. Deterministic."""
    Zs = zsets(p); C = {Z: cand(p, t, Z) for Z in Zs}
    removed = []; rem = set(); R = set(Zs)

    def removable(Z):
        hi = rem | {Z}
        return any(sum(1 for c in L if c in hi) < m for L in C[Z])
    for Z in sorted((Z for Z in Zs if d1.d1_drop(p, 2 * p + 1 - m if m > 1 else 2 * p + 1, t, Z)), reverse=True):
        assert removable(Z), (p, t, Z)
        removed.append(Z); rem.add(Z); R.discard(Z)
    while True:
        cands = [Z for Z in R if removable(Z)]
        if not cands: break

        def cost(Z):
            hi = rem | {Z}; n = 0
            for Y in R:
                if Y == Z or not removable(Y): continue
                hiY = hi | {Y}
                if not any(sum(1 for c in L if c in hiY) < m for L in C[Y]): n += 1
            return n
        Z = min(cands, key=lambda Z: (cost(Z), tuple(-x for x in Z)))
        removed.append(Z); rem.add(Z); R.discard(Z)
    order = sorted(R) + removed[::-1]
    assert sorted(order) == sorted(Zs)
    return {Z: i for i, Z in enumerate(order)}


def load_keys(path=KEYS_PATH, sha=KEYS_SHA16):
    """the pinned p = 13 keys {t: {Z: key}}; the file's sha must equal KEYS_SHA16 and each key must be a permutation"""
    h = sha16(path)
    if h != sha: raise SystemExit(f'dropd1o: key table {path} sha {h} != pinned {sha}')
    K = {}
    for ln in open(path).read().split('\n'):
        if not ln.strip(): continue
        t, i, z, _ = ln.split('\t')
        K.setdefault(int(t), {})[tuple(map(int, z.split(',')))] = int(i)
    for t in reps(13):
        assert sorted(K[t]) == zsets(13) and sorted(K[t].values()) == list(range(220)), t
    assert sorted(K) == sorted(reps(13))
    return K


_KEYS = {}


def key(p, t):
    """K_t: the pinned table for p = 13, build_key(p, t) (m = 1) for other p (tests only)"""
    if p == 13:
        if (13, t) not in _KEYS: _KEYS.update({(13, tt): v for tt, v in load_keys().items()})
    elif (p, t) not in _KEYS:
        _KEYS[(p, t)] = build_key(p, t)
    return _KEYS[(p, t)]


def d1o_drop(p, s, t, Z, K=None, bb=True):
    """the rule of §3, evaluated from the key K (default: key(p, t))"""
    Z = tuple(sorted(Z)); K = key(p, t) if K is None else K; m = m_of(p, s, bb); kz = K[Z]
    return any(sum(1 for c in L if K[c] >= kz) < m for L in cand(p, t, Z))


def keep_rows(rows, s, r11d=False, bb=True, p=13):
    """rows: lists [idx, type, M, T, B2, B3, t, Z]; yields (row, d1o, r11) for every row"""
    orb = {}; memo = {}
    for r in rows:
        t = int(r[6]); Z = tuple(map(int, r[7].split(',')))
        if (t, Z) not in memo: memo[(t, Z)] = d1o_drop(p, s, t, Z, bb=bb)
        r11 = False
        if r11d:
            kk = tuple(r[2:6])
            if kk not in orb: orb[kk] = d1.orbit0(d1.pencil(*kk, p=p), p)
            r11 = d1.r11d_drop(p, t, Z, orb[kk])
        yield r, memo[(t, Z)], r11


def table_lines(K, p=13):
    out = []
    for t in reps(p):
        for Z, i in sorted(K[t].items(), key=lambda x: x[1]):
            out.append('\t'.join([str(t), str(i), ','.join(map(str, Z)), 'DROP' if d1o_drop(p, 2 * p + 1, t, Z, K[t]) else 'keep']))
    return out


def main(argv):
    if argv and argv[0] == '--table':
        print('\n'.join(table_lines(load_keys()))); return
    if argv and argv[0] == '--build':
        print('\n'.join(table_lines({t: build_key(13, t) for t in reps(13)}))); return
    if argv and argv[0] == '--sha':
        print(f'dropd1o {sha16(os.path.abspath(__file__))} keys {sha16(KEYS_PATH)} (pinned {KEYS_SHA16})'); return
    k, s = int(argv[0]), int(argv[1]); opts = argv[2:]
    r11d = '--r11d' in opts
    if '--rows' in opts: text = open(opts[opts.index('--rows') + 1]).read()
    else: text = subprocess.run([sys.executable, os.path.join(D, 'mkcaseq.py'), str(k), str(s)], capture_output=True,
                                text=True, check=True).stdout
    rows = [l.split('\t') for l in text.split('\n') if l.strip()]
    n = na = nb = 0; kept = []; dropped = []
    for r, a, b in keep_rows(rows, s, r11d):
        n += 1; na += a; nb += b
        (dropped if (a or b) else kept).append(r)
    if '--idx' in opts: print(' '.join(d1.ranges(int(r[0]) for r in kept)))
    elif '--dropped' in opts:
        for r in dropped: print(r[0])
    else:
        for r in kept: print('\t'.join(r))
    print(f'{k}-{s}: {n} items, m = {m_of(13, s)}, D1o drops {na}' + (f', R11d drops {nb}' if r11d else '') +
          f', kept {len(kept)} (dropd1o {sha16(os.path.abspath(__file__))}, keys {KEYS_SHA16})', file=sys.stderr)


if __name__ == '__main__':
    main(sys.argv[1:])
