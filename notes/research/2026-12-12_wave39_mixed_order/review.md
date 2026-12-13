# Adversarial review: W39-mixed-order (memo.md, scripts/, data/)

Reviewer date: 2026-12-13. One core, nice 19, about 10 CPU-minutes. Independent scripts were kept in the reviewer's
scratchpad and are not added to the repo. No other repo files were edited and nothing was committed.

## Verdict: GO as a NO-ROUTE record, after the required edits below. Not a route to proof.

The algebra is correct. I re-derived it in full (Prop 1, Lemma 2 (i)–(iii), Lemma 3, §4(a)(b), the LS count) and
found no error. Two framing problems need fixing before the TRIED_LOG entry goes in:

- **Novelty.** Both main "solid" items are already in the repo:
  - Prop 1 (|U| affine in one parameter) is stated in W37-recombine Prop A1 (spectrum form).
  - Lemma 2(ii) (Ball leaves the centre untouched) is W37-recombine A1.
  The memo does not cite W37-recombine at all.
- **Overstatement.** "Ball adds nothing at the centre" holds only for the s-determined fold ⌈T/3⌉. With the set's own
  fold, Ball does cut at the centre, conditionally (R2 below). The route verdict does not change.

## Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Prop 1: t2+t3 = F, t3+3t4 = D, \|U\| = F+(D−t3)/3, I(s) | **CONFIRMED** (re-derived; F in s = 2q+u re-expanded; independent recount on results/q7_cap4 and q11_cap4 with my own PG(2,p) code: t = (23,9,13,12) and (84,0,28,21), both identities exact, θ = 0.591 and 1.000). **Novelty claim REFUTED**: W37-recombine memo §1, Prop A1 "spectrum form" already writes t2 = 3t4 − Q3, t3 = Q2 − 3t4, \|U\| = Q2 − Q3 + t4. That is exactly "\|U\| ⟺ one parameter". |
| 1' | Corollary 1 (an \|U\|-bound contradicts the moments ⟺ it forces t3 < 0, resp. t2 < 0; the lens goal is NO on the slice) | CONFIRMED (logic). Same shape as W31 Prop 2.1. |
| 2(i) | L(s) − s(s−1)/12 = F/2 | CONFIRMED in general: L − C(s,2)/6 = s(q+1) − C(s,2)/2 − N = F/2. |
| 2(ii) | L − (t+½)(p+1) ≥ (p − (u²−5u+11))/6 with t = ⌈T/3⌉; no cut for (u−5/2)² < p − 4.75 | Algebra CONFIRMED. **REPEAT** of W37-recombine A1 ("the centre (\|u\| ≤ √(14p)) is untouched for every residue", slack (5/2−r)p in D+t2 units, i.e. p/6 in \|U\| units for r = 2, the same constant). **OVERSTATED** as a statement about Ball: see R2. |
| 2(ii) data | 5,310 cut / 2,269 killed / 0 central, p ≤ 1009 | Reproduced exactly. Hygiene: `ball_vs_pin.py` only enforces 2 ≤ t < p, while Ball needs t < p/2. With t < p/2 enforced the counts are 5,294 / 2,259 / 0. The script also uses min((t+½)(p+1), (t+1)p), not the (t+½)(p+1) of Lemma 2; say so. |
| 2(iii) | L − (t+1)p ≥ ((7u−u²)/2 − 3)/3 ≥ 0 for 1 ≤ u ≤ 6 | CONFIRMED. "Near the centre" must be stated as 1 ≤ u ≤ 6. For other u the bound is negative, though small. |
| 3 | τ_P = (3q+4−s−e_P)/3; Σe_P = 4t2+3t3; n_Q = (T+e_Q)/3; Σ_{Q∉S} e_Q = 2t2(q−1)+t3(q−2); congruences | CONFIRMED. n_Q uses n_0(Q) = 0, i.e. that S is blocking; state this. Data spot-checked: S_A τ = 9 and 27 at q = 27, 81; p = 11 witness τ = e = 4. Mod-3 part is a repeat of W28-p1 (memo says so). Related: BARRIERS row W33 "tangent regularity does not separate char 3 from primes". |
| 4(a) | Unweighted dual directions trivially all determined | CONFIRMED (pigeonhole). |
| 4(b) | Weighted classes uniform mod q | CONFIRMED (s − T − 1 = q). Repeat of W37 Lemma W (cited). |
| 4(c) | ν_U at the LS ceiling (p−3)/2 at p = 7, 13, 17; 2/6 flags at p = 11; 5 at q = 9 | CONFIRMED where checked. LS count re-derived: q points on the q lines through the dual point m*, so a graph; vertical direction excluded; undetermined ≤ p − (p+3)/2. Independent brute force over all transversals on results/q7_cap4, 4 random flags: max non-concurrent ν_U = 2 = ceiling on all 4 (CP-SAT agrees). **Labelling error**: p = 13 and 17 are C = 5 witnesses (q13_cap5, q17_cap5), and the summary and TRIED_LOG draft present them alongside the cap-4 lens without saying so. "ν_U = 5 for S_A" holds on 3/6 flags only (5,5,3,3,3,5). q = 27: status UNKNOWN with no feasible solution, correctly reported as non-evidence. |
| 4(c) reading | Saturation gives no constraint on S | CONFIRMED, and stronger than stated. Control: **random** sets of 34 lines in PG(2,7) (same size as U, no S behind them) also reach ν = 2 = ceiling on 6/6 flags. Saturation is generic for dense line sets, so the x^{(p+1)/2} sub-configuration carries no information about S. Add this control. |
| 5 | θ = t3/F: primes 0.25–1.00, q = 9 LS 0.11–0.89, S_A 0.64–0.66 | CONFIRMED from table.txt (θ(S_A) = 16/25, 52/79, 160/241). Data label correct. The p = 5, 7 values are local-search sets of small size; "prime cap-4 sets" should say p = 5, 7, 11 only. |
| Route | ROUTE TO PROOF: no | AGREED. |

## R2 (refutation of the strong form of claim 2): Ball with the set's own fold cuts at the centre

Lemma 2 uses t = ⌈T/3⌉. The actual fold of U is t_S = min over all points of the number of U-lines through them:

- off S, n_Q = (T+e_Q)/3;
- on S, n_P = (s−1+e_P)/3, which is never the minimum.

So t_S = ⌈T/3⌉ + k exactly when min_{Q∉S} e_Q = r + 3k, where r = (−T) mod 3. The memo's own data show k ≥ 1 occurs:
`atmin = 0` for ls_q5 seed0, ls_q7 seed1, ls_q9 seed1 and seed5.

Reviewer check over 11 ≤ p ≤ 1009, every size s in the central band (u−5/2)² < p − 4.75, with Ball applicable
(t_S < p/2):

- **k = 2:** Ball removes every admissible t3 at all 6,586 central pairs. Most of this already follows from averaging
  (mean e_Q ≈ 6 − t3/q), so it is not new in substance.
- **k = 1:** Ball cuts t3 strictly beyond the averaging bound Σ_{Q∉S} e_Q ≥ (r+3)(N−s) at **all 6,598** central pairs.
  At 654 pairs (all r = 2) it removes every t3 that averaging leaves. Examples:
  - p = 1009, u = 2: averaging gives t3 ≤ 2017, Ball gives t3 ≤ 1510 (θ ≤ 0.50).
  - p = 101, u = 0: averaging gives t3 ≤ 94, Ball gives t3 ≤ 40.

So the precise statement is:

> At central sizes, either some Q ∉ S has n_Q = ⌈T/3⌉ (e_Q = r), or t3 is bounded well below what the moments and
> averaging allow (and the size is impossible at 654 central pairs with r = 2).

This is a genuine, if weak, Ball contribution at the centre. It is not in W28-p6 or W37-recombine: W37 notes that the
fold may exceed ⌈T/3⌉ but uses monotonicity only, and W28-p6 measured fold = ⌈T/3⌉ in 228/229 instances.

It is **not** a route. The branch "some Q has e_Q = r" is satisfied by S_A(9, 27, 81) (atmin > 0) and by the prime
cap-4 witnesses q7_cap4 and q11_cap4, so there is no separation, and Tarski still applies.

The memo's sentences need to be weakened: "the first two links contribute nothing at the centre beyond Proposition 1"
and the TRIED_LOG line "Prop 4.1 and Ball are weaker than that fixing at the window centre". (Reviewer scripts:
fold.py and fold2.py, reproducible from this description in a few lines.)

## Hygiene and repeat check

- BARRIERS_INDEX rows W28-p6, W33-sdp-prime-axioms and W37 ("nothing at the centre") cover Ball on U. TRIED_LOG entries
  W28-p6-cap4prime, W37-mine-blocking, W37-recombine (A1) and W31-directions cover Ball on U and LS on S.
- New relative to the repo:
  - the dual-transversal ν_U computation;
  - the τ_P ≈ q/3 refutation of the "bounded tangent degree" premise (the formula is elementary);
  - the θ table;
  - R2 above (reviewer's).
- Labels are otherwise appropriate. "Exhaustive check" is fine for the arithmetic scan.
- Scripts run; the q = 9 data depend on plane.py's GF(9) model. The reviewer checked that it is a field (associativity,
  distributivity, inverses at q = 9 and 27). Record the reduction polynomial in data/ls/q9_*.txt headers or in the memo.
- Nothing outside the directory was edited (as claimed).

## REQUIRED edits

- **E1 (novelty).** In §1 and the summary, replace "the repo does not state '|U| ⟺ t3' explicitly" with a citation:
  "already explicit in W37-recombine Prop A1 (spectrum form: |U| = Q2 − Q3 + t4)". Prop 1 is then a restatement.
- **E2 (repeat).** Lemma 2(ii) and its p ≤ 1009 scan: cite W37-recombine A1 ("centre untouched, slack (5/2−r)p") and
  BARRIERS rows W28-p6, W33, W37. Mark it as a restatement in |U| coordinates, not a new result.
- **E3 (overstatement, R2).** Scope Lemma 2 and §6 to "Ball applied with the fold ⌈T/3⌉ determined by s". Add the
  conditional statement of R2 (fold ⌈T/3⌉+1 ⇒ t3 cut beyond averaging at every central pair; impossible at 654 r = 2
  central pairs; fold ⌈T/3⌉+2 impossible at the centre), labelled reviewer-data / solid mod Ball. Note that S_A(3^r),
  q7_cap4 and q11_cap4 sit in the fold = ⌈T/3⌉ branch, so there is no separation. Update the summary and TRIED_LOG
  wording accordingly.
- **E4 (script hypothesis).** ball_vs_pin.py: enforce t < p/2, or report both counts (5,310/2,269 vs 5,294/2,259).
  State that the script uses min((t+½)(p+1), (t+1)p).
- **E5 (labels in §4(c), summary item 4 and TRIED_LOG).**
  - Mark that p = 13, 17 (and p = 31) are C = 5 or C = 6 witnesses.
  - "ν_U = 5 for S_A" should read "on 3 of 6 flags".
  - Add the reviewer's random-line-set control (ν = ceiling on 6/6 flags at p = 7), which shows saturation is generic.
- **E6.** Lemma 2(iii) / summary item 3: say "for 1 ≤ u ≤ 6" instead of "near the centre". Lemma 3: state the
  hypothesis that S is blocking (n_0(Q) = 0).
- **E7.** §5: "prime cap-4" data are p = 5, 7, 11 only (local search at p = 5, 7). Record the GF(9) reduction
  polynomial used for data/ls/q9_*.

## GO / NO-GO

GO for filing as a no-route TRIED_LOG entry once E1–E7 are applied. NO-GO for any "new result" or novelty wording on
Prop 1 or Lemma 2.

SURVIVES AS ROUTE TO PROOF: no — |U| is pinned by the moments up to one parameter (already explicit in W37-recombine).
Ball with the s-determined fold is a repeat of W37 A1. Ball with the set's own fold gives only a conditional cut whose
other branch the char-3 sets and the prime witnesses both satisfy. LS saturation on U is generic (random line sets
saturate too), so the chain gives no inequality that a prime (1..4)-set could fail.
