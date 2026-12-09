# P0-type pruning of the all-t4 pencil split by counting (q = 13; branch explore/typeprune)

## 1. What is pruned
The all-t4 split of case (k, s) (`compute/allt4/`, ENCODING.md §20) takes P0 ∈ S with v4(P0) = k. Its type
(v1, v2, v3, k) is in the list T(k, s) = {v1 + v2 + v3 = 14 − k, v2 + 2v3 = s − 1 − 3k, v1 ≥ 1}, and the split runs every
type in T(k, s). Here we prove, for some cases, that a smaller list K' ⊆ T(k, s) suffices.

## 2. The logical step
**Claim.** Let U = T(k, s) \ K'. Suppose that for every spectrum t = (t1..t4) (t_i ≥ 0, Σ t_i = 183, Σ i t_i = 14s,
Σ i(i−1) t_i = s(s−1), 4 t4 ≤ ks) there is an exact certificate that no minimal cap-4 blocking set S of case (k, s)
with spectrum t has *all* its k-points (S-points on k four-secants) of a type in U. Then every minimal S of case (k, s)
has a k-point P0 whose type is in K', and the items (type ∈ K', pencil, t, Z) of `mkcase.py` cover every such S.

*Proof.* Let S be minimal of case (k, s) with spectrum t. Then t satisfies the three standard equations (ENCODING §1)
and 4 t4 = Σ_{P∈S} v4(P) ≤ ks, so a certificate for t exists. S has a k-point (k is the maximum of v4 on S), and the type
of each k-point lies in T(k, s) (the two point equations and v1 ≥ 1 by minimality, §3). If no k-point had a type in K',
all would have types in U, contradicting the certificate. Choose P0 as a k-point with type in K'. The normal form
(§5, §12.1–12.4) and the pencil/Z split (§9, §20) accept *any* S-point with v4 = k as P0 (no choice among k-points is
used anywhere: 12.1 lists the admissible data, and P0 only needs f(P0) = k and a tangent), so the normal form of S is in
an item with P0-type in K'. ∎

What a certificate means: `verify_l2bbK.py` (stdlib, Fraction; a byte copy of `compute/l2cat/verify_l2bb.py`, the
reviewed level-2 verifier, with one change: S-types with v4 = k are restricted to the file's `ktypes` = U) checks that
level-1 (E0–E2 of results/counting/NOTE.md) has no integer solution in which every v4 = k type lies in U and some S-point
has v4 = k, or that every such integer solution fails level 2. No lemma filters (LEMMAS off), no split files.
`check_prune.py k s K'` enumerates the spectra itself (stdlib), requires one certificate per spectrum with ktypes = U
and the right (k, s, t), and runs the verifier on each; it prints `PRUNING VERIFIED`.

## 3. Pencils
A pencil representative only says which slopes μ at P0 carry which line type; its multiset of line types is the P0
type. The counting systems (level 1 and level 2) are invariant under PGL(3,13) and see a point only through its type
(and at level 2 the multisets of types on lines), so they cannot distinguish two pencils of the same type: counting
cannot prune pencil representatives beyond the type. (Not attempted further.)

## 4. Files
`l2bbK.py` (generator, diff to l2cat/l2bb.py: the KTYPES filter), `verify_l2bbK.py`, `run.py k s U [t4,..]`
(generator + verifier per t4, writes `certs/<k>-<s>_<U>_t<t4>.json.gz` and a log line in `certs/<k>-<s>_<U>.txt`),
`check_prune.py`, `explore1.py`/`explore2.py` (LP/MILP exploration of which subsets U are feasible; not evidence).

## 5. Results (all level 1; `check_all.txt`: 9 × PRUNING VERIFIED)
Every exclusion below is a level-1 certificate (Farkas leaves / bound propagation in the l2bb tree format), one per
spectrum, checked by `verify_l2bbK.py`; `check_prune.py` re-enumerates the spectra. Items = reps × 660.

| case | kept P0 types K' (reps) | excluded U | items before → after |
|---|---|---|---|
| 6-25 | (5,0,3):83 | (2,6,0),(3,4,1),(4,2,2) | 749,100 → 54,780 |
| 7-26 | (4,2,1):170, (5,0,2):38 | (3,4,0) | 178,200 → 137,280 |
| 7-27 | (3,3,1):222, (4,1,2):170 | (2,5,0) | 283,800 → 258,720 |
| 7-28 | (4,0,3):62 | (1,6,0),(2,4,1),(3,2,2) | 386,760 → 40,920 |
| 8-29 | (3,2,1):85, (4,0,2):29 | (2,4,0) | 94,380 → 75,240 |
| 8-30 | (3,1,2):85 | (1,5,0),(2,3,1) | 118,800 → 56,100 |
| 8-31 | (3,0,3):31 | (1,4,1),(2,2,2) | 141,240 → 20,460 |
| 9-32 | (3,0,2):12 | (1,4,0),(2,2,1) | 32,340 → 7,920 |
| 10-33 | (3,0,1):3 | (2,2,0) | 5,940 → 1,980 |
| 7-25, 8-27, 8-28, 9-30, 9-31 | unchanged | — | 84,480; 25,740; 48,840; 12,540; 20,460 |

Total over the 14 multi-type cases: 2,182,620 → 845,460 items.

**Limits (screening, not evidence).** The level-1 choices are optimal for level 1 (`explore1.py`: K' must meet every
minimal LP-feasible U; integer level 1, `explore2.py`, gives the same sets). Level 2 does not prune further: for every
further candidate U a level-2 survivor (an integer level-1 type vector feasible for the level-2 LP) was found
(`screen.py`, SCREEN=1): 7-25 U={(4,3,0)} t4=35 (full run: 356 survivors), U={(5,1,1)} t4=35; 7-26 U={(3,4,0),(4,2,1)}
t4=43, U={(4,2,1)} t4=43,44,45; 7-27 U={(2,5,0),(3,3,1)} t4=40,41 (full runs: 1 and 21 survivors; t4=42 excluded),
U={(2,5,0),(4,1,2)} t4=40; 8-29 U={(2,4,0),(3,2,1)} t4=56, U={(3,2,1)} t4=56; 8-27, 8-28, 9-30, 9-31: each single
type has a survivor at the first L1-feasible t4. A t4-dependent split (add a t4 constraint to items of a type) or
level-3 arguments would be needed to go further.

## 6. t4-dependent plans (`plan_t4.txt`, `check_ranges.py`, `check_ranges.txt`: ALL PLANS VERIFIED)
For a spectrum t let K'(t4) = {P0 types tau with t4 in R_tau}. Claim: every minimal S of case (k,s) with spectrum t has
a k-point with type in K'(t4) (none at all if K'(t4) is empty). Same proof as §2, applied per spectrum: the certificate
for t4 says no S with that spectrum has all k-points of types in U(t4) = T \ K'(t4). Choose P0 as a k-point with type
in K'(t4); its item (type tau) then has t4(S) in R_tau, so items of type tau may carry the constraint "t4 in R_tau".
`check_ranges.py` enumerates the spectra itself and verifies one certificate per spectrum with U(t4). All level 1,
except 7-27 t4 = 42 (U = {(2,5,0),(3,3,1)}, level 2, 100 certificates). Plans: see `plan_t4.txt`.
Encoding: `gen826allR.py` = compute/allt4/gen826all.py + `--t4set "a-b,c,..."` (Sinz counter g_j <-> #4-secants >= j,
full equivalence; units g_{lo}, ¬g_{hi+1} and one clause ¬g_v ∨ g_{v+1} per gap value v). `test_t4set.py`: byte-identical
without the option; on the q=7 test sets and Klein's q=11 set, random normal forms are accepted when the set contains the
true t4 and rejected otherwise (gap, above, below).
Level-2 screening of narrower ranges (not evidence): survivors for 7-27 U={(2,5,0),(4,1,2)} t4=40,41; 8-29
U={(2,4,0),(3,2,1)} t4=56,57,58; 7-25 U={(4,3,0)} and U={(5,1,1)} at t4=35..38. So no range shrinks further.

## 7. Cost of --t4set (`measure_results.tsv`, local kissat 4.0.4 -n, 3-4 jobs in parallel, wall seconds; not evidence)
| item | none | --t4set |
|---|---|---|
| 7-26 (4,2,1) x3 | 151 / 162 / 229 | 172 / 157 / 246 (42-45) |
| 7-27 (3,3,1) x2 | 1031 / 891 | 1370 / 979 (40-41) |
| 7-27 (3,3,1) #3, 8-29 (3,2,1) #1 | >1200 / >1200 | not measured (container restarts) |
No speed-up; the t4 counter costs a little. The t4 plans are therefore mainly useful as a proof-level fact (fewer
spectra per item), not for solver time.

## 8. Pencils
The polynomial (Rédei) route on the pencil at P0 with L0 at infinity: every line through a point of L0 \ {P0} meets
A = S \ {P0} in 1..4 points, so Π_{a∈A}(X − z_a + yμ_a) is divisible by X^p − X for every y, giving e_j(μ-multiset) = 0
for s−p−1 < j < p−1. This range is empty for s ≥ 25, so the route is vacuous for every open case.
