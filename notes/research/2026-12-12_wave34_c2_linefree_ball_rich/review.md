# Adversarial review: W34-c2_linefree_ball_rich

Date: 13 December 2026. Reviewer: independent pass, one core at nice 19, about 25 CPU-min. Read: memo.md, every
script, every file in out/, the W28-p6, W33, W37-mine-blocking and W37-recombine entries of TRIED_LOG.md, and
BARRIERS_INDEX.md. No other file was edited and no git operation was run.

Independent code: own PG(2,p) construction, own moment enumeration, own CP-SAT model for U, own checker that
re-tests t-fold, line-freeness, richness, the moment range of |U| and the Lemma S identity. It imports nothing from
the repo. The scripts are in the session scratchpad (indep.py, run1.py, run2.py), not in the repo, as instructed.

## Verdicts per claim

| # | claim | verdict |
|---|---|---|
| 1 | \|P*∩U\| = (s−1+2v2+v3)/3 ≥ ⌈(s−1)/3⌉ | **CONFIRMED** (re-derived by hand from v1+..+v4 = p+1 and v2+2v3+3v4 = s−1). |
| 2 | 3\|U\| = T(p+1)+p+2t2+t3 | **CONFIRMED** (by hand: 3\|U\| = Σ(k−1)t_k + 2t2 + t3, and Σ(k−1)t_k = s(p+1) − N = T(p+1) + p). |
| 3 | 2(t2+t3) = 6p−4+5a−a² | **CONFIRMED** (Σ(k−1)(4−k)t_k = −s(s−1) + 4s(p+1) − 4N). |
| 4 | E_max table (7p/3, 2p, 5p/3 + (5a−a²−c)/3) and E_min | **CONFIRMED** for E_max (all three residues re-derived). **Not new.** The "3.3–4.7 × Ball" factor is already W28-p6 and BARRIERS row 46. W37-recombine A1 already gave the exact Ball row on the whole window. Label it as a re-derivation. |
| 5 | Lemma S identity and B = 5p − 10/3 + (25a−5a²)/6 | **CONFIRMED** (closed form re-derived by hand; identity checked exactly on 4 independent witnesses: LHS = RHS to 1e−12). Weights 2, 1, 1/3, 0, 0, 1/3, 1, 2 correct. **Novelty wording rejected**: it is two lines (Σx(x−1) = s(s−1) plus double counting Σ_U x = Σ_P \|P*∩U\|). The memo itself calls it "a rewriting of the moment equations". Use "elementary; no novelty claimed". |
| 5b | Consequence 2: "the left side equals t2/3 plus the richness surplus" | **WRONG AS WORDED.** For U = {x ≥ 2}, F = S the left side equals t2/3 exactly; it is B that equals t2/3 plus the surplus Σ_U x − sr. |
| 6 | (ii) W28 generic t-fold sets admit no rich blocking family (p = 13) | **CONFIRMED as stated, but weaker than "14 cases".** Three of the 14 are valid=False (padding missed its target), so 11 valid cases. One random padding per target. The rich set R does not block in every case, so the conclusion does not depend on the min-blocking CP-SAT. |
| 7 | R0 feasible at p = 11, 13, 17 with E ≤ 7p/3 | **CONFIRMED independently** where re-run. The p = 13 repo 29-point (1..5)-set as F gives OPTIMAL \|U\| = 92, E = 22 (matches the unsaved console claim). p = 11, s = 24: E = 15 (matches). p = 11, s = 27: E = 16 with another F (memo 17; not a conflict). In the 29-set witness U contains 2 lines of F-load 1, 32 of load 2 and 19 of load 5, as Lemma S allows. p = 17 was not re-run (budget); its solutions were not saved, so the only check is the in-script asserts. Those use the same PG/U_range code, so they are not "independent code" as the memo says. |
| 8 | "p = 13, s = 26, greedy F with load 6 gives E = 22" (console, unsaved) | **UNVERIFIED.** Not saved and not re-run here. Drop it or label [unverified]. |
| 9 | Off-centre (1..5)-sets at p = 17 (s = 44) and p = 19 (s = 50) give R0 infeasible | **CONFIRMED** from out/relaxF_cap5_p17_19.out (not re-run). Correctly scoped to the upper window. |
| 10 | Controls: q = 27 54-set line-free, E = 35, richness 19..27; q = 9 sizes 18, 19, 20, 28 line-free, s = 22 not | **CONSISTENT** (type (470,27,52,208) sums to 757 and gives \|U\| = 287 = 9·28+35; in the moment range [≈278, ≈306]). Not recomputed: no independent GF(27) here. Side remark worth recording: the q = 9, s = 28 set has \|U\| = 63 < (t+½)(q+1) = 65, so Ball's bound fails at q = 9 as it should (q not prime). |
| 11 | "Since PG(2,11) has a real (1..4)-set (s = 21), no primality-using contradiction from R0 can hold at p = 11 anyway" | **NON SEQUITUR.** A set at s = 21 says nothing about s = 22..27. The correct statement: a proof for large p does not need to work at p = 11, so p = 11 witnesses are weak evidence. |
| 12 | "No structured Ball bound built from fold, line-freeness, richness and \|U\| can reach the centre" | **OVERSTATED.** It is shown only for p ≤ 17 (and at p = 17 only at s = 36, 39). For p ≥ 19 no witness exists. Whether R0 is feasible at large p is the existence of near-(1..4)-sets with O(p) defects, which the memo itself (§5) labels heuristic and open. The claim must be scoped: "refuted for p ≤ 17; for large p it reduces to a ±1 version of the problem". This is still enough for the plan's KILL criterion, as a barrier of the data/heuristic kind. |
| 13 | "Ball route dead in both branches" / the line-free branch framing | **OBSOLETE FRAMING.** W37-mine-blocking Result A (VERIFIED, BARRIERS row 86) shows Ball's Thm 4.2 has no line-free hypothesis for t ≥ 2. So the line-free / non-line-free split of the Ball route no longer exists. The memo must cite W37 and say "Ball route on U (with richness) dead". In R0 the line-free constraint (≤ p lines per point) is harmless: it only makes R0 tighter, so feasibility is a stronger statement. |
| 14 | "Richness adds nothing that separates primes from q = 27" | **TOO STRONG; see the new data below.** It holds for R0 (U unconstrained by F). It is untested, and at p = 13 so far false-looking, for the coupled level sec2. |

## New data from this review (sec2 = U ⊆ lines of F-load ≥ 2, plus all R0 constraints)

These are the memo's main "untried variant". F is a CP-SAT blocking set with load ≤ 5 (≤ 6 as fallback), 25 s per F,
40 s per U, at most 2 F per size.

| p | s | sec2 result |
|---|---|---|
| 11 | 23 | FEASIBLE, E = 19 (E_max 21.7) |
| 11 | 24 | INFEASIBLE (1 F) |
| 11 | 25, 26 | INFEASIBLE (2 F each) |
| 11 | 27 | FEASIBLE, E = 24 (E_max 24.3) |
| 13 | 29 | INFEASIBLE (repo 29-set, confirms the memo's console run; plus 1 CP-SAT F) |
| 13 | 30, 31 | INFEASIBLE (2 F each) |
| 13 | 26, 27, 28 | no F with load ≤ 6 found in 25 s |

Reading:
- sec2 is the first level where richness bites at p = 13: 0 of 7 tested F (sizes 29..31) admit a U.
- At p = 11 it is feasible at 2 of the 5 sizes. So sec2 does not kill everything, which is good for a relaxation. But
  p = 11 is weak evidence (claim 11).
- sec2 is satisfied automatically by every real (1..4)-set (q = 9, 27 controls). The q = 27 54-set therefore passes
  it, and a sec2 contradiction would have to use primality somewhere other than Ball, which only sees U. **So even
  a sec2 contradiction is not a Ball-route result.** It is a coupled (U, F) statement close to the original problem.
  At p = 13 the original problem is already infeasible (computer proof), so sec2 infeasibility there is uninformative
  until a prime with a real near-centre (1..4)-set is tested, or p = 17 / 19 is reached.
- This does not rescue the route. It should go into the memo as data, replacing "untried", and it shows that the
  sentence "richness adds nothing" holds only at the R0 level.

## Repeat check

- E_max / 3.3–4.7 × Ball: repeat of W28-p6 (and W37-recombine A1 for the whole window). Fine as a re-derivation,
  but it must be labelled as such.
- "Counting-level axioms + Ball rows cannot separate primes from q = 3^r": repeat in spirit of W33-sdp-prime-axioms
  (Tarski barrier, BARRIERS row 76). W34 adds geometric (not just counting) witnesses at primes p ≤ 17, which is new
  as data.
- Lemma S: no earlier (x−3)(x−4) weighting found in the repo markdown (grep). It is elementary, as above.
- Richness of the dual lines P* and the R0 / sec2 relaxations: not found in TRIED_LOG. This is a new entry, not a
  repeat.

## Does the chain compose?

(i) → Lemma S → "richness = O(p)-stability" → (iii) witnesses → KILL. Every step is valid. The logical gap is the
jump from "witnesses at p ≤ 17" to "no bound can reach the centre", which needs claim 12's scoping. The second gap is
"richness adds nothing", which needs claim 14's scoping. Neither gap changes the verdict ROUTE TO PROOF: no, because
any route through Ball on U only sees U, and R0 is exactly what Ball sees plus richness.

## Hygiene

- Two console runs are cited without saved output (claim 8; the 29-set run is now independently confirmed).
- out/sweep_R0_p11_13.out comes from an older script version (documented in §7: acceptable, but say which line can
  differ, p = 13, s = 27).
- The joint model relax.py result (UNKNOWN in 60 s) has no saved output.
- "Every solution was re-checked by independent code": false. The asserts in solveU share PG and U_range with the
  solver. Say "re-checked by in-script asserts"; this review supplies the independent check for p = 11, 13.
- The notation clash in the §1 table footnote ("T ≡ −r mod 3, t = (T+r)/3") reuses r, which elsewhere is the
  richness bound. Rename it (e.g. ρ).
- Resources respected; no git, no other files edited (checked: only memo/scripts/out in the directory before this
  review).

## REQUIRED edits

1. §0, §4 end, §6, §8: replace "no structured Ball bound … can reach the centre" with a statement scoped to p ≤ 17
   (centre sizes listed). Add: "for large p, R0 feasibility is the existence of near-(1..4)-sets with O(p) defects
   (open; heuristic)".
2. Cite W37-mine-blocking Result A: Ball's Thm 4.2 needs no line-free hypothesis for t ≥ 2. Drop "dead in both
   branches / line-free branch too"; say "Ball route on U, with richness, dead (p ≤ 17 witnesses)". Keep the line-free
   constraint in R0 and note that it only tightens R0.
3. Lemma S: change "not found in the repo / literature read" to "elementary rewriting of the moment identities; no
   novelty claimed". Fix consequence 2: LHS = t2/3, and B = t2/3 + richness surplus.
4. §1 / §6: label the E_max table as a re-derivation of W28-p6 (exact form).
5. §3: "14 cases (11 valid; 3 padding misses)".
6. §4: remove or mark [unverified] the p = 13, s = 26, load-6, E = 22 console claim. Mark the 29-set E = 22 as
   "confirmed by independent re-run (review)".
7. §4: replace "re-verified by independent code" with "re-verified by in-script asserts".
8. §4: delete the p = 11 non sequitur (claim 11) or reword it as "p = 11 is weak evidence".
9. §5 / §8 untried variants: replace "sec2 … untried" with the review's sec2 table (p = 11 feasible at s = 23, 27;
   p = 13 infeasible for 7 F at s = 29..31). Add that sec2 is a coupled (U, F) condition, not a Ball-route statement.
   Scope "richness adds nothing" to R0.
10. §1 table footnote: rename the residue symbol r → ρ.

## GO / NO-GO

GO for recording as a barrier / dead-end entry (W34-c2_linefree_ball_rich), after edits 1–10. The KILL criterion is met
in its scoped form. NO-GO for any claim that the Ball route is dead for all p, and for any novelty claim.

Next idea, if this line is pursued at all, and outside the Ball route: test sec2 at p = 17, 19 centre sizes with a
better F generator, and at q = 9, 27 with near-(1..4) F that are not real sets. The aim is to see whether sec2
infeasibility is prime-specific or only reflects how rare near-(1..4) F are. Expect it to collapse into the original
problem (W30–W33 obstruction).

SURVIVES AS ROUTE TO PROOF: no — Ball's bound only sees U, and U-plus-richness (R0) has verified witnesses at primes p = 11, 13, 17 with excess well below E_max (independently confirmed at p = 11, 13). The only constraint that bites (sec2 coupling, 0/7 at p = 13) is a coupled (U, F) condition close to the original problem, not a Ball-route bound.
