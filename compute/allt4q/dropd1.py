#!/usr/bin/env python3
"""Drop rule D1 (and optionally R11d) on the item list of the all-t4 split with kept P0 types (mkcaseq.py).
usage (repo root): python3 compute/allt4q/dropd1.py k s [--r11d] [--m1] [--idx] [--rows FILE]
  Reads the rows of `mkcaseq.py k s` (or FILE, same format) and prints the rows that are KEPT, verbatim (original idx,
  same order); a summary goes to stderr. --r11d also drops by R11d. --m1 uses m = 1 (minimality only, no
  Blokhuis-Brouwer). --idx prints the kept indices as ranges a-b (the todo.txt format of run_case.sh) instead of rows.
mkcaseq.py, its output and the items.sha of the case dirs are unchanged: a kept row keeps its idx and its CNF.

NOTE
====
Notation: ENCODING.md §5 (normal form), §12 (R4 = 12.4, R8 = 12.6), §20; ../harditems/NOTE.md §2 (Lemma 2.3, --clsvec);
NOTE.md here (coverage (a)-(c)). p = 13. An item is (P0 type, canonical pencil τ, t ∈ reps = {3, 2, 4}, Z), where
S ∩ L1 = {P0, (1,0,0), (1,0,1), (1,0,t)} and S ∩ L2 = {P0} ∪ {(1,1,z) : z ∈ Z}, Z ⊂ {1..12}. Its CNF is
`genh.py <item args> --clsvec --drop pt`.

1. Setting. S a minimal cap-4 blocking set of case (k, s), P0 ∈ S with v4(P0) = k of a kept type (coverage (a)), F* a
   frame (L0, L1, L2) whose pencil is the canonical τ and whose class vector is lexmin (Lemma 2.3). N(F*) = the normal
   forms built from F* (§5 steps 3-6) with an ordering (Q1, R) of S ∩ L1 \\ {P0} giving t ∈ reps (R4) and any tangent
   M1 at Q1. Lemma 2.3's proof uses nothing of (Q1, R, M1) beyond t ∈ reps, so every N ∈ N(F*) satisfies the CNF of
   item (type, τ, t, Z(N)); τ and t (the unique rep of cls(L1)) are the same for all of N(F*). Let N* ∈ N(F*) have the
   lexmin Z.

2. Lemma R8g. In N*, let (q, r) be an ordering of two of {0, 1, t} such that (w - q)/(r - q) = t, w the third
   ("admissible": it keeps t), and e ∈ F_p. If the line ℓ through (1,0,q) and (1,1,e) is a tangent of S, then
   sorted((Z - e)/(r - q)) ≥lex Z.
   Proof. h(x,y,z) = (x, y, (z - q x - (e - q) y)/(r - q)) fixes P0 = (0,0,1) and {x = 0}, and has β = 0, δ = α in
   ENCODING.md 12.2, so it fixes every line through P0: L0, L1, L2, all 4-secants, τ and all classes are unchanged.
   On L1, (1,0,z) -> (1,0,(z - q)/(r - q)): (1,0,q) -> (1,0,0), (1,0,r) -> (1,0,1), (1,0,w) -> (1,0,t). On L2,
   (1,1,z) -> (1,1,(z - e)/(r - q)), so ℓ -> the line through (1,0,0), (1,1,0), i.e. {z = 0}. Hence h(N*) is the normal
   form of S built from F*, the ordering (Q1, R) = (preimages of (1,0,q), (1,0,r)), which gives t ∈ reps, and the
   tangent M1 = preimage of ℓ at Q1 (the normalising map of given data is unique, §12.1). So h(N*) ∈ N(F*), with
   Z' = sorted((Z - e)/(r - q)), and Z' ≥lex Z by the choice of N*. ∎
   (ℓ a tangent at (1,0,q) gives (1,1,e) ∉ S, i.e. e ∉ Z. R8 = ENCODING.md 12.6 is the case (q, r) = (0, 1).)
   Only t-preserving orderings may be used: another ordering gives a t' ∉ reps, i.e. a normal form outside the split.

3. Rule D1. m = max(1, 2p + 1 - s) (--m1: m = 1). Drop the item (τ, t, Z) if for some admissible (q, r)
   #{e ∈ F_p \\ Z : sorted((Z - e)/(r - q)) ≥lex Z} < m.
   Proof that no N* lies in a dropped item. Q' = (1,0,q) ∈ S. The lines through Q' are L1 and, for e ∈ F_p, the line
   ℓ_e through Q' and (1,1,e): every line through Q' other than L1 = P0Q' misses P0, so it meets L2 = {y = x} in one
   point (1,1,e), and distinct lines give distinct e. L1 is a 4-secant, so the tangents at Q' are among the ℓ_e, and by
   R8g each has e in the counted set. Q' has at least 1 tangent (S minimal, ENCODING.md §3) and at least 2p + 1 - s
   tangents (Blokhuis-Brouwer 1986: every point of a minimal blocking set B of PG(2,q) lies on at least 2q + 1 - |B|
   tangents; = Lemma P (P1), the `--tan` of ../c624_t36, ../c724_t39). So the count is ≥ m. ∎
   Coverage. For every S, kept P0 and leader frame F*, the item of N* is kept by D1 and its N* satisfies R4, the
   --clsvec clauses (Lemma 2.3, frame unchanged), the type pruning (P0 unchanged) and --drop pt (a relaxation). With
   NOTE.md (a)-(c): UNSAT of every KEPT item CNF excludes the case. D1 changes no CNF.
   Dependency: m = 2 for s = 25 (6-25, 7-25) uses Blokhuis-Brouwer 1986; for s ≥ 26, m = 1 and only minimality is
   used. With m = 1, D1 drops nothing at t = 3 (one ordering, (0,1), and e = 0 counts since Z - 0 = Z); it drops only
   through the extra orderings at t = 2 and t = 4.

4. Rule R11d (--r11d). Stab(τ).0 = {F[1] : F ∈ genh.frames(τ)} (the L1-slopes of the frames that map τ to itself).
   If 1 ∈ Stab(τ).0, drop the items with rank(cls(Z)) < rank(cls(t)) (ranks G < H < E of genh.t_classes; cls(Z) =
   class of (Z3 - Z1)/(Z2 - Z1), Z sorted).
   Proof. For the frame F with F[1] = 1 the first coordinate of the --clsvec comparison v(id) ≤lex v(F) is
   cls(L1) = cls(t) against cls(g_F⁻¹(0)) = cls(L2) = cls(Z), two constants; if rank(cls Z) < rank(cls t), genh.py
   emits the empty clause. So these items are UNSAT by Lemma 2.3 as encoded, and dropping them is a consequence of
   it. It saves no solver time (they are the "contradiction by propagation" items of ../harditems/NOTE.md §4.2). The
   rank order must be genh's; any other order is inconsistent with --clsvec. (q, r, e) of D1 change neither cls(Z) nor
   cls(t) nor Stab(τ), so D1 and R11d combine.

5. Counts (this program; kept rows, D1 / D1 + R11d; m = 2 at s = 25, else 1):
     9-29     4,620 ->  4,340 ->  4,078        8-27    25,740 ->  24,180 ->  23,394
     7-25    84,480 -> 71,168 -> 70,700 (D1 with --m1: 79,360)      6-25 (closed)  54,780 -> 46,148 -> 45,914
   Per case D1 keeps 0.939 of the items (s ≥ 26) and 0.842 (s = 25). Over the 16 open cases + 9-29 + 6-25 (all but
   8-26): 852,720 -> 787,536 (D1, -7.6%) -> 782,380 (D1 + R11d). The R11d part is already trivial (§4).
   (An earlier estimate 2.19M -> 1.96M counted every P0 type, not the kept types of mkcaseq.py.)

6. Tests (`test_dropd1.py`, about 10-15 min under load): (1) the counts above, kept rows = a subsequence of mkcaseq.py rows, --idx
   = the kept indices; (2) R11d: sampled R11d-dropped items of 9-29 and 8-27 have an empty clause in the --clsvec
   --drop pt CNF, sampled kept items of the pencils with 1 ∈ Stab(τ).0 do not; (3) positive control on real sets
   (results/test_sets made minimal by greedy removal of tangent-free points, results/q7_cap4.txt, Klein's
   results/q11_cap4.txt): for every P0 with v4 = k and every leader frame, all normal forms with t ∈ reps and every
   tangent M1 by linear algebra (find_T); in each (frame, t) group the min-Z item is kept by D1 (with BB and with m = 1)
   and by R11d; the set of Z of the group = {sorted((Z* - e)/(r - q)) : (q, r) admissible, ℓ_e a tangent at (1,0,q)}
   (R8g exactly); every point has ≥ 2p + 1 - s tangents; D1 drops some non-min Z (non-vacuity).
   Review (workflow, 2 agents, 2026-12-09): sound. Proof re-derived from scratch; end-to-end tests on the repo sets
   and 45 minimal PG(2,7) sets; positive control on 1,268 minimal PG(2,7) sets (1.34M normal forms) and Klein's set,
   no kept-item drop; 282,484 synthetic p = 13 checks of the R8g map; counts reproduced independently.
"""
import itertools, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(D, '..', 'harditems'))
from genh import frames, class_rank

def orderings(t, p):
    """(q, r) with {q, r, w} = {0, 1, t} and (w - q)/(r - q) = t (the orderings of S ∩ L1 \\ P0 that keep t)"""
    return [(q, r) for q, r, w in itertools.permutations((0, 1, t % p)) if (w - q) * pow(r - q, -1, p) % p == t % p]

def zimg(Z, e, q, r, p):
    """Z of the normal form re-normalised at Q1 = (1,0,q), R = (1,0,r), M1 = line (1,0,q)(1,1,e)"""
    f = pow(r - q, -1, p)
    return tuple(sorted((z - e) * f % p for z in Z))

def m_of(p, s, bb=True):
    return max(1, 2 * p + 1 - s) if bb else 1

def d1_drop(p, s, t, Z, bb=True):
    Z = tuple(sorted(Z)); m = m_of(p, s, bb)
    return any(sum(1 for e in range(p) if e not in Z and zimg(Z, e, q, r, p) >= Z) < m for q, r in orderings(t, p))

def orbit0(pen, p):
    """Stab(τ).0 = {F[1] : F in genh.frames(τ)}; pen = {mu: size} for mu in 0..p-1"""
    return {F[1] for F in frames(pen, p)}

def cls_Z(Z, p):
    a, b, c = sorted(Z)
    return class_rank(p)((c - a) * pow(b - a, -1, p))

def r11d_drop(p, t, Z, orb):
    return 1 in orb and cls_Z(Z, p) < class_rank(p)(t)

def pencil(M, T, B2, B3, p=13):
    """as gen826all.py --pencil "M;T;B2;B3" """
    pen = {0: 4, 1: 4}
    for sz, part in zip((4, 1, 2, 3), (M, T, B2, B3)):
        for m in part.split(','):
            if m and m != '-': pen[int(m)] = sz
    assert sorted(pen) == list(range(p)), pen
    return pen

def keep_rows(rows, s, r11d=False, bb=True, p=13):
    """rows: lists [idx, type, M, T, B2, B3, t, Z]; yields (row, d1, r11) for every row"""
    orb = {}
    for r in rows:
        t = int(r[6]); Z = tuple(map(int, r[7].split(',')))
        d1 = d1_drop(p, s, t, Z, bb); r11 = False
        if r11d:
            key = tuple(r[2:6])
            if key not in orb: orb[key] = orbit0(pencil(*key, p=p), p)
            r11 = r11d_drop(p, t, Z, orb[key])
        yield r, d1, r11

def ranges(ix):
    out = []; ix = sorted(ix); j = 0
    while j < len(ix):
        a = j
        while j + 1 < len(ix) and ix[j + 1] == ix[j] + 1: j += 1
        out.append(str(ix[a]) if a == j else f'{ix[a]}-{ix[j]}'); j += 1
    return out

def main(argv):
    k, s = int(argv[0]), int(argv[1]); opts = argv[2:]
    r11d, bb, idx = '--r11d' in opts, '--m1' not in opts, '--idx' in opts
    if '--rows' in opts: text = open(opts[opts.index('--rows') + 1]).read()
    else: text = subprocess.run([sys.executable, os.path.join(D, 'mkcaseq.py'), str(k), str(s)], capture_output=True, text=True, check=True).stdout
    rows = [l.split('\t') for l in text.split('\n') if l.strip()]
    n = nd1 = nr = 0; kept = []
    for r, d1, r11 in keep_rows(rows, s, r11d, bb):
        n += 1; nd1 += d1; nr += r11
        if not (d1 or r11): kept.append(r)
    if idx: print(' '.join(ranges(int(r[0]) for r in kept)))
    else:
        for r in kept: print('\t'.join(r))
    print(f'{k}-{s}: {n} items, m = {m_of(13, s, bb)}, D1 drops {nd1}' + (f', R11d drops {nr}' if r11d else '') +
          f', kept {len(kept)}', file=sys.stderr)

if __name__ == '__main__':
    main(sys.argv[1:])
