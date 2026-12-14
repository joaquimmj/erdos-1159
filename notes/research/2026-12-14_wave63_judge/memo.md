# Wave 63 — judge memo

Date: 2026-12-14. Labels: PROVED / SKETCH / HEURISTIC / NUMERICAL / FALSE / UNCHECKED.
Literature: Asgarli–Ghioca–Yip, arXiv:2510.15332 (DCC 94 (2026) 217). Its curve-union theorems cover
unions of boundedly many bounded-degree curves. Nothing below goes beyond that class except where stated.
External input: the external notes (research/alteration, fc1a5e3), read-only, not reviewed before this wave.

Memos judged:
- `2026-12-14_wave63_review_grid`, `_review_cubic`, `_review_conic` (reviews);
- `2026-12-14_wave63_grid_truth`, `_cb_closure`, `_collinear_energy`, `_central_generic`, `_qmodel_test` (attacks);
- `2026-12-14_wave63_direct` (direct line, not in the review list; judged here as well).

Own computation:
- `scripts/ep_anneal.py`, output `out/ep_anneal.jsonl`. This tests statement E_p of the direct line (§3).

## 1. Status of the external chain fc1a5e3

| piece | judge status | basis |
|---|---|---|
| grid_dispersion main theorem (dispersed cap-C ⇒ o(n⁴) grids) | SKETCH, repairable (R1–R6), ineffective | review_grid; identity (3) symbolic, kernel lemma 0/2000 failures |
| grid_dispersion "primality essential" | FALSE as stated | only char → ∞ is used (review_grid; qmodel_test agrees) |
| grid_dispersion §5 char-3 example (x, x^{3^j}) | PROVED + NUMERICAL (q = 27, 243) | review_grid, cb_closure Prop 5 |
| grid_dispersion §4a/§4b consequences | UNCHECKED | depend on negative_concentration.md (never reviewed) |
| cubic_gap (1)–(4), §4, §6 | PROVED, constants ineffective (window non-empty only for p ≳ 10⁴, HEURISTIC) | review_cubic G1–G12 |
| cubic_gap §5 ("complete cubic locus") | conditional; covers a band of ≈ 0.05√p sizes only | review_cubic G11 |
| cubic_joint Thms 1, 2, Corollary | SKETCH, repairable (J3 to be written out); FALSE in char 3, as it must be | review_cubic J3–J7, qmodel_test |
| conic_mixing (o(p) points on a conic, cap 4) | SKETCH, repairable; δ ineffective; does not use primality | review_conic |
| defect_support (D ≥ 5q/3 − O(√q), class B) | PROVED for class B only | review_conic, ≈ 750 SAT sets |
| defect_deletion | PROVED for classes A/B; FALSE if quoted for all cap-4 sets (class C, q = 8, D = 10) | review_conic |
| cusp_modes Thm 2 | SKETCH (asymptotic, effective only around p ~ 10^13); Thm 1 UNCHECKED | review_conic |

Overall the chain is honest sketch-level mathematics with no fatal error found. It is cap-4 only throughout:
- identity (2) fixes s ≈ 2p only for C = 4;
- by W49 union-averaging, any cap-(C+3) extension implies NO_C (PROVED given W49).

Even completed, the chain gives at best "c(p) ≥ 5 in restricted classes", not c → ∞. Every step that fails at
q = 3^r fails through the characteristic, never through non-primality (qmodel_test calibration table). The
honest summary is therefore "large characteristic is the resource", not "primality".

## 2. Target: "incidence constraints force a positive proportion of closed grids"

Verdict: **EQUIV_NO_C_OR_MEDIALITY**.

- In the cubic-residual class it is equivalent to NoCubic4 (grid_truth). It holds only vacuously. SKETCH, given
  GD + cubic_joint Thm 1 + the cubic_gap §6 pair budget.
- In geometry-only form T′ it is the 1% form of W5 mediality. Order of strength: Conjecture T ⇒ T′ ⇒ no
  dispersed near-STS.
- On a whole (1..C)-set it cannot beat NO_{C−3}, because union sets T ∪ cubic carry ≈ N⁴ closed grids
  (cb_closure Prop 3, PROVED).
- Cayley–Bacharach is blind to closure (cb_closure Lemmas 1–2, PROVED).
- Incidence theorems give upper bounds, while closure needs a lower bound a factor n above random. CS is
  saturated identically on closed and unclosed systems (collinear_energy, PROVED parts).
- Data (NUMERICAL): every non-cubic object closes at the random rate (n·κ ≈ 1–1.7), including the exact planar
  STS(19) at p = 11.

Not FALSE (no counterexample at large p), but it carries no content beyond NoCubic4 / Conjecture T.

## 3. The direct line's statement E_p(C), with a judge computation

The direct memo reduces both obstacles to E_p(C): for large p there is no U with
- |U| ≥ εp,
- cap C,
- ≥ εp² collinear triples,
- dispersed.

Its Prop 2 (E_p(4) ⇒ NO_4) is conditional on the external centre statement (negative_concentration), which
is UNCHECKED.

Its argument that random sets are not counterexamples ("Θ(p²) deletions needed") miscounts: one deleted point
fixes many overloaded lines. **Plain alteration** does not produce a counterexample: it only reaches size
≈ p^{3/4} (HEURISTIC). **Local search** does much better.

NUMERICAL (`scripts/ep_anneal.py`): simulated annealing on n = p points, cap 4, maximising T3 = Σ C(k_L,3).
Random starts, with no curve bias.

| p | T3/p² | max load | richest sampled conic |
|---|---|---|---|
| 31 | 0.202 | 4 | 8 |
| 53 | 0.197 | 4 | 9 |
| 101 | 0.180, 0.183 | 4 | 9 |
| 151 | 0.172 | 4 | 10 |
| 211 | 0.166 | 5 (3 overloaded lines, removable by ≤ 3 deletions) | 9 |

About 67–71% of pairs lie on 3- or 4-point lines. The slow drift is consistent with the fixed iteration budget.

Caveat: dispersion is checked only by sampling conics through 5 random points, a weak test. No cubic test was
run. The grid_truth C1 sets of the same kind had at most 14/101 points on a cubic.

Conclusion (HEURISTIC + NUMERICAL): E_p(4) with ε ≈ 0.15 is very probably FALSE. Cap-4, size-p, dispersed-looking
sets with ≈ p²/6 collinear triples exist up to p = 211 with no visible decay. So "many triples + cap + dispersed"
is not contradictory; the blocking condition must enter. The E_p route therefore collapses back to statements
that use blocking, i.e. the NO_C-equivalent family (W59–W62 rows). This also supports the reading of
grid_dispersion §4b ("no contradiction results").

## 4. Per-memo verdicts

- **review_grid**: accepted. Correct downgrade of "primality essential" to FALSE.
- **review_cubic**: accepted. "Bearing on #1159" GAP_SERIOUS is right.
- **review_conic**: accepted. The class-C correction to defect_deletion must be carried wherever the result is quoted.
- **grid_truth**: accepted as a REFORMULATION / EQUIV result. Its SAT and annealing data are small-p only.
- **cb_closure**: accepted as a BARRIER.
  - Prop 4 is conditional on unreviewed external notes.
  - Prop 5 is a known-type char-3 family (no priority).
- **collinear_energy**: accepted as a BARRIER.
  - Tool constants (Rudnev, ARL) are quoted from earlier abstract checks, not primary sources.
  - The a ≥ 2 lift claim is HEURISTIC.
- **central_generic**: accepted.
  - Theorem R and Prop 2.2 are PROVED (char-free).
  - (K_eps) is an inverse step with no mechanism.
  - The data (κ = 2q − 5..6) argue against it at small q.
  - Option (b) is a partial repeat of W26/W46.
- **qmodel_test**: accepted. Calibration: every q = 3^r failure is characteristic-driven. Prop 1 (joint split
  frequency 0 versus 1/36) is PROVED in char 3.
- **direct**:
  - Lemma 1 (T3 ≥ (q² − q − 1/4)/2 for every blocking set) is PROVED and elementary.
  - Prop 3 is PROVED given GD.
  - Prop 2 is conditional on unreviewed notes.
  - E_p is very probably FALSE (§3). The "random sets need Θ(p²) deletions" argument is incorrect.

## 5. Lines for a deepen round

Only one line passes the filter (NO only, not tried, a step that must fail at q = 27).

**nocubic4-xprojection.** NoCubic4 (no (1..4)-set of PG(2,p), p large, contains all but h0 points of an
absolutely irreducible cubic X) through the exact projection pattern from points of X.

Setup:
- Let R be the residual set, |R| ≈ p.
- Up to O(p) exceptional lines, R meets every 3-secant of X once and every external line of X once, and the
  1-secants of X in 0 or 3 points.

The pattern seen from x ∈ X: project R from x, so that π_x : X → P¹ has degree 2 and is branched at 4 points.
Then (PROVED from the counts above, up to O(p) errors):
- every split direction carries exactly one point of R;
- every non-split direction carries 0 or 3 points of R.

So π_{x*}1_R = 1_{split} + 3·1_{A_x}, with |A_x| ≈ p/6, for all p choices of x simultaneously.

At q = 27, S_A realises this pattern exactly. So the proof must spend char > 3 at an identifiable step, e.g. the
double-cover / strange-curve degeneration of qmodel_test Prop 1.

Not selected:
- E_p (very probably false, §3);
- (K_eps) (data against it; an inverse step);
- all grid / incidence / Cayley–Bacharach variants (barriers above).

## 6. TRIED_LOG rows

- W63-review-grid — adversarial review of the external grid_dispersion (o(n⁴) grids for dispersed cap-C sets) — SKETCH correct, repairs R1–R6, ineffective; "primality essential" FALSE (large characteristic suffices); char-3 example verified at q = 27, 243; an upper bound only, no route to NO_C.
- W63-review-cubic — review of the external cubic_gap / cubic_joint — cubic_gap (1)–(4) PROVED (ineffective); cubic_joint Thms 1–2 SKETCH, FALSE in char 3 as required; §5 conditional on a thin band; cap-4 only (W49: cap-(C+3) versions imply NO_C).
- W63-review-conic — review of conic_mixing, defect_support, defect_deletion, cusp_modes — conic theorem SKETCH (no primality used); D ≥ 5q/3 for class B PROVED; defect_deletion FALSE for class C (q = 8, D = 10) if quoted generally; cusp_modes Thm 2 effective only around p ~ 10^13.
- W63-grid-truth — "near-Steiner residual forces positive grid density" — EQUIV: ⇔ NoCubic4 given three external sketches; geometry-only form = 1% Conjecture T; all non-cubic data at the random rate (n·κ ≈ 1–1.7).
- W63-cb-closure — Cayley–Bacharach pencils for 3×3 grid closure — BARRIER: CB tautological, pencil counts blind to the 9th point; union sets T ∪ cubic make whole-set forcing ≥ NO_{C−3}; char-3 dispersed half closes every grid.
- W63-collinear-energy — SdZ / Rudnev / Vinh / Bays–Breuillard / Tao ARL for grid closure at n ≍ p — BARRIER: upper-bound tools, CS saturated identically on closed and unclosed systems; exponent gaps n^{1/2}, n², p^{3/4}; only an inverse theorem (Conjecture T) would do.
- W63-central-generic — central regime D ≈ 3p, higher-degree defect polynomials, p-rank — BARRIER: identity stops at degree 2(q−1) (Prop 2.2 trivial at 3(q−1)); Theorem R (hole-leaving covers ⇒ curves, char-free) PROVED; route needs (K_eps) = non-dispersion input; κ = 2q−5..6 at q ≤ 11; p-rank partial repeat W26/W46.
- W63-qmodel-test — calibration of the external chain on S_A, q = 27, 81, 243 — every failing step fails through characteristic 3, none through non-primality; joint split frequency 0 vs 1/36 in char 3 (PROVED).
- W63-direct — reduction of both external obstacles to E_p(C) (dispersed cap-C sets with εp² triples) — Lemma 1 (T3 bound for blocking sets) PROVED; Prop 2 conditional on unreviewed negative_concentration; E_p very probably FALSE (see W63-judge-ep).
- W63-judge-ep — annealing test of E_p(4), n = p, cap 4, p = 31..211 — NUMERICAL: T3/p² ≈ 0.20 → 0.17, max load 4 (p ≤ 151), no rich conic seen; E_p(4) very probably FALSE, so blocking must be used and the route returns to the NO_C-equivalent family.

## 7. BARRIERS_INDEX rows

| Route | Result | Memo |
|---|---|---|
| Forcing closed 3×3 grids from incidence data (near-Steiner residuals, Cayley–Bacharach pencils, SdZ/Rudnev/Vinh/BB/ARL) (wave 63) | BARRIER / EQUIV: in the cubic-residual class ⇔ NoCubic4 (given external sketches); geometry-only form = 1% Conjecture T; CB pencil counts blind to closure; whole-set forcing ≥ NO_{C−3} (union sets); incidence tools are upper bounds; data at the random rate | 2026-12-14_wave63_grid_truth, _cb_closure, _collinear_energy |
| Defect-support polynomial method at the window centre D ≥ 2q − 1 (wave 63) | BARRIER: identity only to degree 2(q−1); every variant is an instance of Theorem R (hole-leaving covers ⇒ bounded-degree curves), so non-dispersion is needed as input ((K_eps), unsupported by data κ = 2q − 5..6) | 2026-12-14_wave63_central_generic |
| "Dispersed + bounded cap + εp² collinear triples is impossible" (E_p) (wave 63) | very probably FALSE (NUMERICAL, annealing to p = 211, T3 ≈ 0.17p² at cap 4); a NO argument must use blocking | 2026-12-14_wave63_direct, _judge |
| External chain fc1a5e3 at q = 3^r (wave 63) | calibration: every prime-separating step uses characteristic > 3 (or > p0(C)), never primality; for general C the analogous steps must exclude char ≤ C − 1 | 2026-12-14_wave63_qmodel_test |

## 8. Odds (French)

Chaîne externe : esquisse sérieuse, sans erreur fatale, mais limitée au cap 4. Même complétée, elle ne donnerait
que c(p) ≥ 5 dans des classes restreintes.
- Probabilité que NoCubic4 soit démontré par la ligne retenue : environ 10 %.
- Probabilité que la vague 63 rapproche d'une preuve de c(PG(2,p)) → ∞ : < 1 %, inchangée.
- La cible « grilles fermées » est une reformulation de la conjecture T / NoCubic4, pas une étape.
- E_p est très probablement faux d'après les données.
