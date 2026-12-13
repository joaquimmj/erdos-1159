# Wave 50: cap 6 at p = 71 and 73 outside the gl2/mm catalogue (W50-cap6-71-73)

Status: research memo, reviewed (review.md); GO as a records/DATA entry (not a proof route): c(PG(2,71)) <= 6 (213 points, Stab(S) = F21 exactly, 4 checkers), novelty vs the Illés–Pisinger tables not checked; nothing at 73 (uncertified verdicts, coverage holes). Review edits 1–11 applied (9 and 10 by citing review.md). Wave 50 was stopped during deepen (STATUS_STOPPED.md): the files under `out/deepen/`, `scripts/deepen/` and `witnesses/deepen/` are partial and UNREVIEWED; nothing in them is cited here.

Question: are there (1..6)-sets (blocking sets that meet every line in at most 6 points) in PG(2,71) and PG(2,73)?
Before this note the best known cap in the repo at both primes was 7 (Illés–Pisinger tables unread) (Klein set at 71, 189 points; a 252-point set at 73 with orbits 9, 9, 18, 36×6). W47-cap6-p59-target swept gl2:d:f and mm:m at 71 and 73 with no hit.

## 1. Result (SOLID): c(PG(2,71)) <= 6

- File `witnesses/q71_K6_dg_7_1_3_cy.txt`, 213 = 3p points.
  - sha256 `dd78f519eac659d7ed1957c5b54c340a71699c6d186922c8650f49ba4a540f37`.
- Line histogram {1: 1281, 2: 1116, 3: 742, 4: 861, 5: 525, 6: 588} (sum 5113 = 71² + 71 + 1).
- Checked by four programs that share no code with the search (`out/verify_all.txt` records the first two; the
  last two print OK on the review's re-run, see review.md item 1):
  - `src/verify.py` (all lines against all points);
  - `compute/sweep/verify_pairs.py` (pair counting);
  - `compute/lsinv/verify_lines.py` (pencil loads);
  - `notes/research/2026-12-13_wave47_cap6_p59_target/scripts/check_dual.py` (explicit pencils, incidence total).

  All four print OK.
- Symmetry: S is invariant under the group G = <g, c> of order 21:
  - g = diag(45, 32, 1) = diag(w, w³, 1), w = 45 of order 7 mod 71;
  - c: (x, y, z) -> (y, z, x).

  G is the Frobenius group C_7 ⋊ C_3. In PGL(3,71) the eigenvalue exponents of g are (1, 3, 0) ~ (2, 4, 1) up to a
  scalar, that is {1, 2, 4}, the squares mod 7. So G is the monomial form of the F21 subgroup of the Klein group
  PSL(2,7), which exists here because 7 | p − 1.
- Structure (`scripts/describe71.py`):
  - S = {(1:0:0), (0:1:0), (0:0:1)} ∪ (10 regular G-orbits of size 21);
  - each side of the fundamental triangle carries exactly 2 points of S (its two vertices);
  - S is not invariant under any coordinate transposition, nor under the two non-diagonal Klein generators of
    `compute/lsinv/groups.py` in their frame. Stab(S) = F21 exactly
    (review: the triangle is the unique size-3 line-profile class, so the stabiliser is monomial; all 6·70² monomial
    maps were enumerated and exactly 21 preserve S).
- Why the catalogue missed it:
  - p² + p + 1 = 5113 is prime, so F21 is not a Singer-normaliser subgroup at 71;
  - it is not a mixed-torus (gl2) group, and it is not in mm/mm2;
  - the sweeps ran the whole Klein group (cap 7 at 71), never its F21 subgroup.

  In this note the group is the spec `dg:7:1:3:cy` of `scripts/families.py`: a cyclic diagonal group extended by the
  normalising 3-cycle.
- How it was found: weighted tabu search `lsinv ls` (compute/lsinv/lsinv.c) on the 245-orbit instance.
  - Main run: seed 1, 8 s: NOSOL; dfs 4 s and CP-SAT 6 s: open.
  - Deep run: seed 2, 20 s: NOSOL; seed 3 found S (37 s in all for this spec).
  - Two short seeds failed; no abundance estimate.
- Consequence for the repo table: the best known cap in the repo at p = 71 drops from 7 to 6. Novelty: not found in the repo or in
  the literature read. The Illés–Pisinger tables are still unread (wave 25: Springer login wall).
- Size: |S| = 3p, inside the window [2p, Cp] that the NO-proof requirement in the task statement refers to.

## 2. Families searched (scripts/families.py) and two small lemmas

**(A) dg:m:s:t:X[:j]**: H = <diag(w^s, w^t, 1)>, w of order m, m | p − 1. Classes are taken up to coordinate
permutation (`canon`). X adds a normalising coordinate permutation (transposition or 3-cycle; 's3' adds both). For a
transposition π, the twist j adds π·diag(g^j, 1, 1), allowed when (πD)² ∈ H. This family includes:
- the index-e subgroups of K_r, dg:(p−1)/e:1:r:− (lens source (a)). For e = 2 this is the "chi-twisted" K_r family: the
  orbits on {xy ≠ 0} are the pairs (y/x^r, χ(x)). The p = 41 light-pencil witness of W47 is dg:20:1:3 (canonical
  label dg:20:2:3:−); the pipeline re-finds it in 0.2 s;
- the full split tori K_r (m = p − 1, already in the repo; included only as a control);
- the monomial groups C_m ⋊ C_2 and C_m ⋊ C_3 (lens source (b) on the split side). The hit at 71 is of this type.

**(B) gl2t:d:e** (lens sources (b) and (c)): the mixed torus mu_d < F_{p²}^* acting on AG(2,p) = F_{p²}, extended by the
twisted Frobenius u -> ζu^p with ζ = M^e (e = −1: no extension; e = 0: the gl2:d:1 of W47).
- gl2t:12:−1 is the family of the p = 59 cap-6 set.
- The orbit counts of 7 specs at p = 71 agree with compute/lsinv/orbinc.c (`scripts/orbcheck.py`).
- The group orders (2d or d) were checked by closure for every enumerated spec at p = 47, 53, 59, 71, 73.

**Lemma TF (SOLID, elementary).** Let Γ = F_{p²}^* ⋊ <σ>, σ(u) = u^p, acting on F_{p²}. Let G ≤ Γ with
G ∩ F_{p²}^* = mu_d and G ≠ mu_d. Then G = mu_d ∪ mu_d·ζσ with N(ζ) = ζ^{p+1} ∈ mu_h, h = gcd(d, p − 1). Up to
conjugation by F_{p²}^* there are exactly h·gcd(d, p + 1)/d such groups.

Proof.
- (ζσ)² = ζ^{1+p} = N(ζ) must lie in G ∩ F_p^* = mu_h.
- Conjugation by u -> βu sends ζσ to β^{1−p}ζσ. By Hilbert 90, {β^{1−p}} = ker N. So ζ matters modulo
  mu_d·ker N.
- N induces F_{p²}^*/ker N ≅ F_p^*. Hence the classes correspond to mu_h / N(mu_d), where
  N(mu_d) = mu_{d/gcd(d,p+1)}.

(Review: the count is up to F_{p²}^*-conjugation only; PGL(3,p)-conjugacy may merge classes, so as a count of
distinct searches it is "at most". Label SOLID, folklore-level.)

Check: `scripts/twist_count.py` compares the formula with the enumeration in `enum_gl2t` for all admissible d at all
primes 11..113: 184 cases, 0 mismatches.

At p = 71, d = 12 there are 2 classes:
- e = 0: reflections, 253 orbits;
- e = 35: N(ζ) = −1, a non-square since p ≡ 3 mod 4, so the twisted elements are elliptic of order 4 on AG(2,p).
  217 orbits, TRIVIAL_UNSAT.

**Admissibility (SOLID; Lemma P of W15 applied to the three homology subgroups of H).** The homologies in
H = <diag(w^s, w^t, 1)> with centre (1:0:0), (0:1:0), (0:0:1) form subgroups of orders gcd(t, m), gcd(s, m) and
gcd(s − t, m). An invariant (1..C)-set forces each of these to be ≤ C. `enum_dg` uses this filter. For gl2t the
W47 condition h ≤ C, d/h ≤ C applies. At p = 73 it leaves only d ≤ 6 (the instances have more than 480 orbits).
There is no F21 at 73: 7 divides none of p, p − 1, p + 1, p² + p + 1, so PGL(3,73) has no element of order 7. At 73
the only admissible cy group is dg:3:1:2:cy (Heisenberg, order 9, about 600 orbits). It was excluded by the
orbit-estimate cap (N/m ignores the normaliser), not by Lemma P, and was not run (review item 5b).

## 3. Calibration: is the pipeline able to see cap-6 sets where they are known?
Main-run budgets: lsinv ls 3 s (calibration) or 8 s (71, 73); lsinv dfs 2/4 s; CP-SAT 3/6 s, 1 worker. Specs
with more than 1500 orbits were skipped. In the table, SOL counts distinct groups that gave a hit; every witness passed
src/verify.py and verify_pairs.py (32 files at 41, 47, 53, 61).

| p | specs run (not DUP/SKIP) | SOL | hits by family |
|---|---|---|---|
| 41 | 2 (sanity) | 1 | dg:20:2:3:− (= light-pencil witness family, 122 pts) |
| 47 | 26 | 8 | gl2t:4:23, gl2t:6:23 (twisted Frobenius, not in W47), gl2t:12:−1; K_r index 2 (dg:23:1:{2,3,4}); dg:46 (K_r) |
| 53 | 40 | 13 | gl2t:{6:26, 8:0, 12:−1, 12:13, 24:−1}; index-2/4 K_r (dg:26, dg:13), dg:13:1:4:cy (C_13 ⋊ C_3) |
| 61 | 89 | 10 | dg:{10, 12, 20}:...:xz:j (twisted monomial), dg:15, dg:20, dg:30 (index 2), dg:60 |
| 67 | 47 | 0 | — |

Reading:
- The family is a good lottery at 47, 53 and 61, and misses at 67 under the same budget (as W47's gl2 family did).
- The chi-twisted (index-2) K_r family hits at 41, 47, 53 and 61. At 71 (dg:35) and 73 (dg:36) it gave no hit:
  - 71: UNKNOWN; two classes were INFEASIBLE by CP-SAT in the deep run (dg:35:1:4:−, dg:35:5:1:−);
  - 73: UNKNOWN/NOSOL, and dg:36:4:1:− INFEASIBLE.
- Misses carry no information.
- The calibration runs used the defective dedupe of §4 (12/20/57/28 DUPs at 47/53/61/67, not re-run), so the hit
  counts are lower bounds and the miss at 67 is partly an artefact.
- The calibration witness files were not kept: the hit counts are not re-checkable from stored files.

## 4. Runs at 71 and 73 (out/*.log)
Verdict counts (solver verdicts on G-invariant sets only; EXHAUSTED/INFEASIBLE/TRIVIAL_UNSAT are uncertified; UNKNOWN/
NOSOL are no evidence):
- p = 71: 70 enumerated specs.
  - Main run: 11 EXHAUSTED, 2 TRIVIAL_UNSAT, 30 UNKNOWN, 2 SKIP, 25 DUP.
  - Re-run of the 17 dg DUPs without dedupe: 10 EXHAUSTED, 7 UNKNOWN.
  - Deep run (3 seeds × 20 s ls, 10 s dfs, 30 s CP-SAT) on the 17 UNKNOWN specs with at most 450 orbits:
    1 SOL (dg:7:1:3:cy, §1), 2 INFEASIBLE, 14 UNKNOWN.
  - gl2t:12:−1 (the p = 59 family) stays UNKNOWN; its twisted partner gl2t:12:35 is TRIVIAL_UNSAT.
- p = 73: 133 enumerated specs.
  - Main run: 27 EXHAUSTED, 7 INFEASIBLE, 44 UNKNOWN, 2 SKIP, 53 DUP.
  - DUP re-run (37 specs): 22 EXHAUSTED, 5 INFEASIBLE, 10 UNKNOWN.
  - Deep run (2 seeds × 12 s ls) on the 18 UNKNOWN specs with at most 250 orbits: 18 NOSOL.
  - No hit at 73.

Pipeline defect, found and repaired during the run: `run.py` first skipped any spec whose orbit signature (orbit
count and orbit-size multiset) matched an earlier spec. Distinct canonical classes can share a signature, so the
first pass skipped some non-conjugate groups. The skipped dg specs (DUP of a dg spec) at 71 and 73 were re-run with
NODEDUP=1 (the dup71/dup73 logs above). The repair is incomplete (review item 8):
- at 71, the 8 gl2t-signature DUPs were not re-run; among them **gl2t:8:−1 (C8) is not isomorphic to gl2t:4:35 (Q8)**,
  so C8 at 71 was never searched;
- at 73, 16 dg specs marked DUP_OF gl2t were not re-run (the 6 checked by the review have matching element-order
  profiles; conjugacy is not proved).

## 5. q = 9 and q = 27 (char 3 controls)
(Not re-checkable from stored files: the q = 9, 27 witnesses were not kept.) The dg family over GF(9), GF(27) (own field tables in `scripts/gfplane.py`; checked with `scripts/check_gfq.py`, which shares the field code with the builder, so it is a consistency check only):
- q = 9, C = 4: 11 SOL. Among them the 13-point Baer subplane PG(2,3) (dg:8:2:3, line spectrum {1: 78, 4: 13}) and
  28-point sets with spectrum {1: 28, 4: 63}.
- q = 27:
  - C = 4: 3 SOL, all with 54 = 2q points and spectrum {1: 470, 2: 27, 3: 52, 4: 208}, the size of the two-graph
    construction;
  - C = 5: 3 SOL;
  - C = 6: 10 SOL.

  The cap-4 sets come from dg:13:1:3 and dg:26:2:3, that is from K_3-type groups. In characteristic 3,
  y = c·x³ = c·x^p (for q = 27, x³ is the Frobenius) is an additive graph, so the K_3 index-2 family contains the
  additive two-graph structure. This is the known char-3 YES mechanism (W33, Theorem A/B of W46). At primes
  p ≠ 3 the map x -> x³ is not additive, and the same family gives only "random-level" sets (cap 6 at 41..61).
- Consistency: the family reaches the known optimum c = 4 at q = 9 and 27 in under 1 s. So at prime powers of
  characteristic 3 it sees the structure. At primes it works as a lottery.

## 6. What the hit means (data only)
- One more upper bound. Best known caps over 41..79 now read 5, 5, 6, 6, 6, 6, 6, **6**, 7, 6 (p = 41, 43, 47, 53,
  59, 61, 67, 71, 73, 79). p = 73 is the only prime below 80 with best known cap 7.
- Every model in the repo predicts cap-6 sets at 71 (first-moment threshold p_6 ≈ 79; c ≈ 1.05 ln p ≈ 4.5 + O(1)). So
  the hit does not discriminate between "C bounded" and "C ~ log p".
- Like the p = 59 set, the 71 set fills a hole of the search catalogue (N = p² + p + 1 prime), not a hole of the plane.
  At 73 the available tickets are the dg family with m | 72 (no 3-cycle normaliser, mixed torus only d ≤ 6) and the
  repo groups (Hesse/G216, already swept). This explains why 73 is the hardest prime below 80 for group lotteries
  (heuristic).
- Nothing here uses that p is prime beyond field arithmetic. The hit is a union of 10 regular orbits of a group of
  order 21 plus the triangle vertices: an orbit-union lottery ticket, not a structure that scales.

## 7. Labels
- SOLID:
  - c(PG(2,71)) <= 6 (213 points, 4 independent checkers);
  - Lemma TF (classification of twisted-Frobenius extensions; elementary, probably folklore) with its numerical
    check;
  - the admissibility filter (a restatement of Lemma P);
  - the calibration witnesses at 47, 53, 61 (2 checkers each).
- HEURISTIC: "73 is a catalogue hole" (supported by the group-existence arithmetic, not a theorem).
- NOT EVIDENCE: all UNKNOWN/NOSOL. EXHAUSTED/INFEASIBLE/TRIVIAL_UNSAT are uncertified solver verdicts on invariant sets
  only.
- ROUTE TO PROOF: no. This is a search for upper bounds; nothing bears on boundedness.

## Files
- `scripts/gfplane.py`: GF(q) arithmetic (q prime, 9, 27) and an orbit-incidence builder (own code; instance format of
  compute/lsinv).
- `scripts/families.py`: dg and gl2t families, enumeration with admissibility filters.
- `scripts/run.py`: pipeline (gfplane builder -> lsinv ls/dfs -> CP-SAT). Env: BIN (lsinv binary), TMP, SEEDS,
  NODEDUP.
- `scripts/orbcheck.py`: orbit counts vs compute/lsinv/orbinc.c.
- `scripts/twist_count.py`: Lemma TF numerical check.
- `scripts/describe71.py`: structure of the 71 witness.
- `scripts/check_gfq.py`: load check for q = 9, 27 witnesses.
- `scripts/verify_all.sh`: two repo checkers on `witnesses/`.
- `witnesses/q71_K6_dg_7_1_3_cy.txt`: the result.
- `out/`: RESULT logs (main, dup, deep at 71 and 73; calibration 47, 53, 61, 67; q = 9, 27) and `verify_all.txt`.
  Calibration and q = 9, 27 witness files were kept out of the repo; rerun `run.py` with the given specs.

Reproduce the hit (from this directory, after `gcc -O2 -o <bin>/lsinv compute/lsinv/lsinv.c`):
`SEEDS=3 BIN=<bin> TMP=<scratch> python3 scripts/run.py 71 6 dg:7:1:3:cy <outdir> 20 0 0`.

Compute: at most 2 cores at nice 19, about 95 min wall time (slightly over the 90 min target), at most about 3 core-hours.

## TRIED_LOG entry draft

### W50-cap6-71-73 — cap 6 at p = 71, 73 outside the gl2/mm catalogue (dg monomial families, twisted Frobenius)
- **Question:** are there (1..6)-sets at p = 71, 73 (best known cap 7 at both), using families outside the W47 gl2/mm
  sweep: chi-twisted (index-e) K_r, monomial C_m ⋊ C_2 / C_3, mixed torus with twisted Frobenius, the p = 59 family?
- **Method & exact parameters:**
  - Own orbit-incidence builder (gfplane.py, cross-checked against orbinc on 7 specs) and lsinv ls/dfs plus CP-SAT
    (1 worker).
  - Families:
    - dg:m:s:t:X[:j], cyclic diagonal groups up to S3, Lemma-P filter gcd(s,m), gcd(t,m), gcd(s−t,m) ≤ C, plus
      normalising transposition/3-cycle and twisted transpositions;
    - gl2t:d:e, mixed torus mu_d plus twisted Frobenius u -> ζu^p (Lemma TF: h·gcd(d,p+1)/d classes).
  - Budgets: main 8/4/6 s at 71, 73; deep 3 seeds × 20 s at 71 (17 specs ≤ 450 orbits), 2 × 12 s at 73 (18 specs).
  - Calibration 3/2/3 s at 47, 53, 61, 67; controls at q = 9, 27.
- **Outcome:**
  - SOLID: c(PG(2,71)) <= 6. 213 = 3p points, invariant under the diagonal F21 = <diag(w, w³, 1), 3-cycle>
    (w = 45), 3 vertices + 10 regular orbits; Stab(S) = F21 exactly (review). 4 checkers. sha256 dd78f519…0f37.
    Found by lsinv seed 3 in 37 s; two short seeds failed, no abundance estimate. Not found in the repo or the
    literature read (Illés–Pisinger tables unread).
  - No hit at 73 (133 specs; uncertified EXH/INF on 61, the rest open). Coverage holes: dg:3:1:2:cy (Heisenberg) at 73
    excluded by the orbit cap, 16 dg DUP_OF gl2t specs at 73 and gl2t:8:−1 (C8, skipped as DUP of Q8) at 71 never run.
  - Calibration (lower bounds, defective dedupe): the families hit at 47 (8 groups), 53 (13), 61 (10), 0 at 67. The chi-twisted K_r index-2 family
    hits at 41, 47, 53, 61, not at 71, 73.
  - Twisted-Frobenius classes give new hits at 47 (gl2t:4:23, 6:23) and 53 (12:13).
  - q = 9, 27: the K_3 family reaches cap 4 (Baer 13 points; 54-point two-graph-size sets at q = 27), because x³ is
    additive in char 3.
- **Why it stopped:** budget. Group families are lotteries; the hit gives no structure that scales. At 73 the
  admissible tickets are few (no F21, mixed torus d ≤ 6).
- **Untried variants:**
  - F21-diagonal (and C_m ⋊ C_3 monomial) at other p ≡ 1 mod 7: 113, 127, 197, … (C = 6, 7);
  - longer seeds at 73 on dg:{12, 18, 24, 36} classes;
  - non-cyclic diagonal subgroups C_a × C_b with a ≠ b (Lemma P needs both homology parts ≤ C);
  - F21 inside the Singer normaliser at primes with 7 | p² + p + 1, compared with this monomial form;
  - gl2t:8:−1 (C8) at 71; dg:3:1:2:cy (Heisenberg) at 73 with the orbit cap lifted; the 16 dg DUP_OF gl2t specs at 73.
  - (done in review: Stab(S) = F21 exactly.)
- **Files:** notes/research/2026-12-13_wave50_cap6_71_73/ (memo.md, scripts/, witnesses/, out/).
