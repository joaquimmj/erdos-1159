# W60-torus-note: restricted-class note "Split-torus-invariant (1..C)-sets in PG(2,p) with unbounded index"

Status: research memo, reviewed (review.md for memo.md/note.md, edits E1–E3 applied in note.md; review_deepen.md for deepen.md and paper/); restricted-class results only (sets invariant, or Hamming-close to invariant, under a split-torus subgroup H = H_{s,t}^{(e)} with index e or width t unbounded, asymptotic with explicit constants); correct after E1–E3, publishable as a restricted note at an estimated 40–45%. **Not a route to a proof of c(PG(2,p)) → ∞.** The case e, t both bounded is Asgarli–Ghioca–Yip (AGY, arXiv:2510.15332, DCC 94 (2026) 217) and is not claimed.

## Errata after review.md (authoritative where they differ from the text below)

- **E1.** κ(C) is floored (the first version rounded eight entries up): κ(4..14) = 1.20e−3, 6.62e−4, 2.34e−4, 6.87e−5,
  9.76e−5, 3.68e−5, 1.10e−5, 4.73e−7, 5.99e−6, 2.08e−6, 6.24e−7. The C = 4, t = 4, e = 1 example needs
  p ≥ 4.552·10^10 (4.56·10^10 suffices; the exact κ gives 4.487·10^10). Applied in note.md §7–§8 and below.
- **E2.** "(1..4)-set for every odd r" now has a proof (note.md §11, Proposition 11.1, F_3-linear argument); sources
  for c(PG(2,3^r)) = 4 added (Bruen–Fisher 1974 Thm 12; Béres–Illés 1993 Állítás 2.1 / AGY arXiv:2208.13299
  Rem. 3.7, as recorded in PRIOR_ART.md). Applied in note.md.
- **E3.** Tameness wording: "inertia groups cyclic of orders 2, s(t−s), t, prime to p" (W1) and "prime to p" (M1
  step 2); "primality is used exactly once" is replaced by the list of uses of p ∤ st(t−s) (M1, M2, tameness in W,
  hence the hypotheses of B, C, D). Applied in note.md.
- The final version is `paper/torus_note.tex` (deepen.md), with its own errata from review_deepen.md.

Date: 13 December 2026. Directory: `notes/research/2026-12-13_wave60_torus_note/`. TRIED_LOG id: **W60-torus-note**.
Compute: about 8 minutes on one core at nice 19 (j0 certificate about 4 min, the rest under 1 min each). Scripts in
`scripts/` (run from that directory), outputs in `out/`.
Labels: **solid** (complete proof in note.md, outside inputs quoted), **solid (exact certificate)**, **sketch**,
**heuristic**, **data**, **refuted**.

Sources read: OVERVIEW.md; notes/research/BARRIERS_INDEX.md (moment, torus rows); TRIED_LOG.md table of contents and
the W59/W59b entries; wave-59 synthesis plan.md; the W59 torus directory (memo.md, deepen.md, deepen2.md, review.md,
review_deepen.md, review_deepen2.md); W59-S2-conjecture memo §5 and review; W60-monodromy-check memo; novelty_log.md
(AGY entries; not edited); PRIOR_ART.md (AGY row).

## 1. What was done

`note.md` is a single self-contained write-up of the torus results of wave 59, with every REQUIRED edit of the three
wave-59 torus reviews applied (§3 below), and with three things that were not in the wave-59 files:

1. **Explicit constants everywhere.** The compactness steps of Corollary C and Theorem R* are replaced by an explicit
   cellwise certificate. This gives an explicit window constant κ(C), an explicit prime threshold P1(C), and an
   explicit Hamming tolerance δ(C) = ξ(C)/(C(C+1)) for the robust form (wave 59 had δ(C) only from compactness,
   with LP illustrations). Theorem D gets an explicit absolute threshold p ≥ e^80 (ℯ = Euler's number).
2. **A reproducible exact j0(C) certificate with an independent checker.** Upper bound by exact Taylor bounds on 1264
   rational cells per C; lower bound by an exact rational witness law at j0 − 1; re-checked by a second program (Newton
   differences instead of Stirling numbers, Sturm counts instead of Taylor bounds).
3. **Lemma M1 simplified.** The Kummer field K = L(ρ) of the wave-59 proof equals L(σ) (ρ is a constant times a
   power of σ), so the descent step needs no M ∩ K argument. Lemma W (W4) now accounts for the points over γ = 0, ∞
   in the Weil sum (constant unchanged).

## 2. Results (with numbers)

| # | statement (note.md section) | label | beyond AGY? |
|---|---|---|---|
| A | Prop. A: H-invariant (1..C)-set ⇒ homology parts ≤ C, \|H\| ≤ C(p−1), H ≅ Z_a × Z_b with b ≤ C; cyclic H = H_{s,t}^{(e)} (§3) | solid (A1 re-proved here, 5 lines) | tool |
| M1, M2 | trinomial monodromy S_t; compositum S_t^k; ramification index s(t−s) over 0 (§4) | solid; uses p only via p ∤ st(t−s) | tool |
| W, N | 2g−2+N ≤ (j+2)D; character sums ≤ (j+4)D√p; only degeneracy for j ≤ 2t: two full curves, exponents a, −a, at j = 2t (§5) | solid | tool |
| B | \|M_j − μ^j\| ≤ 5(j+4) t^j e^{j−1} μ^j p^{−1/2}, 1 ≤ j ≤ t, p ≥ (2j+3)² (§6) | solid | yes, e → ∞ |
| B♭ | same with e^{j−1} → 1 + Φ_j, Φ_j = Σ_{q≥2} C(j,q) e^{(q−2)/2} τ^q ≤ (1+√e τ)^j/e (§6) | solid | yes |
| J | j0(C) = 4 (C = 4..7), 6 (8..11), 8 (12..14), exact; witnesses μ = 2, 2, 3, 3, 10/3, 4, 4, 4, 9/2, 5, 5 (§7) | solid (exact certificate, two checkers) | — |
| C | explicit: t ≥ j0, C < (p−1)/(et), p ≥ max(1009, (2j0+3)²), p > P1(C), t^{j0} min(e^{j0−1}, 1+Φ_{j0}) ≤ κ(C)√p ⇒ no invariant (1..C)-set. κ(4) = 1.20e−3, κ(7) = 6.87e−5, κ(11) = 4.73e−7, κ(14) = 6.24e−7 (§8; floored after review E1) | solid | yes for e → ∞ with unboundedly many curves met, or t → ∞ |
| D | C ≥ min{(t−1)/ℯ², (1/25) log p / log(te log p), (p−1)/(et)} for p ≥ e^80 (§9) | solid | yes |
| R* | no (1..C)-set within δ(C)p of an H-invariant set, window t^{j0}e^{j0−1} ≤ κ(C)√p/2; δ(4) = 1.5e−3, δ(7) = 2.8e−4, δ(14) = 8.6e−6 (§10) | solid | yes |
| Q | q = 27: H_{1,3}, H_{1,5}, H_{2,5} two-curve sets ∪ V are (1..4)-sets (55 points, generic {1: 468, 4: 208}, M_1..M_4 = 1.923, 3.692, 7.385, 7.385); q = 243: H_{1,3} stays (1..4) ({1: 39204, 4: 19360}), H_{1,5}, H_{2,5} leave 9680 lines empty; p = 31, 37: all leave lines empty (§11) | solid (exact counts) | — |
| Q' | least tame representation of the H_{1,3} group: width 11 at q = 27, 83 at q = 243; H_{2,5}: 8 and 56; H_{1,5}: 5 (tame) | data (exact enumeration) | — |
| N1 | Theorem B numerics: 136 runs, p ∈ {211, 1009, 2017, 4001}, (s,t) ∈ {(1,3),(1,4),(2,5),(1,6)}, e ≤ 16; max \|M_j/μ^j − 1\| (j ≤ t) at p = 4001: 0.015 (j = 3), 0.042 (j = 4); √p·err/t^j ≤ 0.034 against the proved 5(j+4)e^{j−1} ≥ 35 | data | — |
| N2 | Lemma N numerics at p = 1009: non-degenerate \|T\|/(D√p) ≤ 0.18 (bound j + 4); degenerate \|T\|/p = 0.991, 0.963, 0.928 | data | — |

The explicit thresholds are astronomically large (C = 4, t = 4, e = 1 needs p ≥ 4.552·10^10 in Corollary C), so the
small-prime data test Theorem B, not Corollary C.

## 3. REQUIRED edits of the wave-59 reviews: how each is applied in note.md

| source | edit | where in note.md |
|---|---|---|
| review.md 1 | delete "only H_{1,3}-type groups carry cap-4 sets at q = 27"; record H_{1,5}, H_{2,5} sets (55 pts, {1: 468, 4: 208}), not blocking at q = 243, failure mode | §11 (table, mechanism; failure mode: quantitative for H_{1,5}, wild for H_{2,5}) |
| review.md 2 | AGL(1,3) ≅ S_3 monodromy, index-2 pair, opposite Frobenius signs | §11, first bullet, with the exact joint laws |
| review.md 3 | labels: Theorem B conditional on W28 K*3; Theorem D growth bound written out | K*3 is now Lemmas M1, M2 with full proofs (§4), so B is solid; D fully explicit (§9) |
| review.md 4 | attribution: scheme = W28 §4 Prop. S; B = unconditional analogue of W28 Conjecture J_j; certificate replaces moment_lp.py | §2, last paragraph |
| review.md 5 | "\|H\| ≥ p^{5/6+ε}, t ≥ 4" needs t⁴e³ ≤ p^{1/2−ε} | §8, ε-form |
| review.md 6 | compute time consistency | memo header (single figure) |
| review_deepen 1 | M_4 coefficient 3μm_3 | not applicable: Prop. B+ and the t = 2, 3 LP are not reproduced in the note (pointer in §13) |
| review_deepen 2 | general base points | §1: canonical base points (κ^u, κ^v), sv − tu = 1, curves indexed by κ; all proofs written in these coordinates |
| review_deepen 3 | Theorem F residual: cite the proof of AGY Thm 3.1, not its statement | Theorem F not reproduced; the same precision is applied in §2 (vertices kept via the proof of Thm 3.1 or Lemmas M2 + W) |
| review_deepen 4 | (t−1)/ℯ²; reword "false as stated at q = 27"; ν non-square column | §9 uses (t−1)/ℯ²; §11 conclusion says the theorems are asymptotic for p prime and say nothing at q = 27; the duplicate column is dropped |
| review_deepen2 1 | factor 1.0–2.2 (not 1.0–1.3) | §6, Remark (iii) |
| review_deepen2 2 | SR dispersion maxima averaged over tuples | not applicable: Hypothesis SR is only mentioned as open (§13) |
| review_deepen2 3 | AGY Thm 1.4 blocks with translates x^d − α, not torus orbits | §2, bullet on Thm 1.4 and "two further differences" (i) |
| review_deepen2 4 | vertex (1:0:0) ∉ W: positive proportion from the proof of Thm 3.1 or Lemma M2 | §2 table, first row |
| S2-conjecture review 2 | Lemma R: majority rounding folklore; (b), (c) not found | §10, after Lemma R |
| S2-conjecture review 3, 7 | S2-AI fails at q = 3^r only under the tame reading; S2-AI ⟺ NO_C for p large | §4 below |
| monodromy-check remarks 1–3 | p ∤ st(t−s) suffices; inertia tameness explicit | §4 Remark (labelled sketch), M1 step 2 (Abhyankar) |

## 4. How this plugs into the chain, and the step that fails at q = 27

Chain (wave-59 synthesis): (S2 conjecture) bounded loads ⇒ S is Hamming-close to a set invariant under some H in a
class K; (S1) no set close to an H-invariant set, H ∈ K, has bounded loads for p large; together ⇒ c(PG(2,p)) → ∞.

- **What this note supplies: the S1 link for the torus part of K, now with explicit constants.** Theorem R* is
  exactly the robust S1 statement that Theorem CH (S2-conjecture memo §5.4) uses: with K_torus(C) = {H conjugate to
  H_{s,t}^{(e)}: t ≥ j0(C), t^{j0}e^{j0−1} ≤ κ(C)√p/2}, no (1..C)-set lies within δ(C)p of an H-invariant set,
  p ≥ max(1009, (2j0+3)², 2P1(C)). With B♭ the window widens to t^{j0}(1 + Φ_{j0}(τ(A), e)) ≤ κ√p/2, τ read on the
  Lemma-R rounding A. Explicit δ(C) means the tolerance η*(C) of S2-AI* can now be written as a number:
  η*(C) = ξ(C)/(2C(C+1)) gives η*(4) = 7.7·10⁻⁴, η*(7) = 1.4·10⁻⁴ (via Lemma R; the wave-59 value ξ(4) = 3/8 was the
  LP optimum without error terms and is not a proved constant for finite p).
- **What it does not supply.** The S2 conjecture (S2-AI / RB / X_C) is untouched; by Lemma R + R* it is equivalent to
  NO_C for p large (S2-conjecture review, edit 7), so the chain is a reformulation, not a reduction. Nothing here
  reaches |H| ≤ p^{5/6} for single-orbit-per-curve profiles, where the e^{j−1} loss is sharp for the method.
- **Step that fails at q = 27.** Lemma M1, step 2 (the transposition branch point γ* = w*/κ with w* containing
  t^{−t}): for H_{1,3} at q = 3^r, p = t = 3, so the finite branch point disappears, Lemma M2 fails (the two curves share
  the quadratic resolvent, monodromy of index 2 in S_3 × S_3), and the two-curve set has loads in {1, 4} for every
  odd r. Every tame representation of that group has width ≥ 11 (q = 27) or ≥ 83 (q = 243), so Theorem B over F_q
  would be vacuous there. The other q = 27 cap-4 sets fail either by wildness (H_{2,5}: 3 | t − s) or only
  quantitatively (H_{1,5}: tame, but 5(j+4)t^j/√q = 842 at j = 3), and they stop blocking at q = 243. In prime fields
  p > t is automatic for the widths in the window, which is where primality enters.

## 5. Honest assessment

- Proved (solid): the whole restricted-class package of wave 59, in one self-contained text, with explicit κ(C),
  P1(C), δ(C) and p0 = e^80, and with the j0 certificate reproducible and double-checked.
- Not proved / open: the regime |H| ≤ p^{5/6} for thin profiles (needs square-root cancellation across twists,
  Hypothesis SR, heuristic); widths t ≥ p^{1/8}; Singer subgroups; any bridge from general (1..C)-sets to this class.
- Publication estimate (restricted note, citing AGY): unchanged from the synthesis, about 40%; the explicit constants
  and the self-contained monodromy proof remove the main referee objections listed in the reviews.
- Route to proof: about 1%, unchanged. Invariance under such H forces Poisson statistics (Theorem B), so the class
  is excluded for the same reason random sets are; the class does not contain the known prime witnesses.

## 6. Labels

- Solid: Prop. A; Lemmas M1, M2, W, N; Theorems B, B♭; Corollaries C, C♭ (explicit); Theorem D (p ≥ e^80); Lemmas
  H, R; Theorem R* (explicit δ(C)); §11 exact counts.
- Solid (exact certificate): Proposition J (j0(C), C = 4..14) and the constants κ, P1, ξ.
- Sketch: the extension of M1–B to F_q with p ∤ st(t−s) (§4 Remark); not used by any theorem.
- Data: §12 of note.md (moments, character sums, representation widths).
- Heuristic: none used.
- Novelty: the explicit Corollary C / Theorem R* constants and the explicit threshold in Theorem D are not found in
  the repo / literature read; the underlying statements are the wave-59 results (W59-S1-torus, -deep, -extend),
  reviewed there. Lemma M1 is classical in substance (S. D. Cohen 1980). The moment-LP + Bonferroni scheme is W28 §4
  Prop. S. Majority rounding (Lemma R) is folklore.

## 7. Files

- `note.md` — the note (LaTeX-style markdown).
- `scripts/j0_certificate.py` — exact j0(C) certificate, witnesses, κ(C), P1(C), ξ(C); `out/j0_certificate.txt`,
  `out/j0_certificate_C*.json`.
- `scripts/verify_j0_certificate.py` — independent re-check; `out/verify_j0_certificate.txt`.
- `scripts/gf.py` — finite fields F_{p^r} with tables; `scripts/q3r_examples.py` — q = 9, 27, 243 and p = 31, 37
  two-curve sets; `out/q3r_examples_small.txt`, `out/q3r_examples_243.txt`.
- `scripts/representations.py` — all representations H_{s',t'} of a cyclic torus group; `out/representations.txt`.
- `scripts/moments_test.py`, `scripts/summarize_moments.py` — Theorem B/B♭ tests; `out/moments_test.txt`,
  `out/moments_summary.txt`.
- `scripts/charsum_lemmaN.py` — Lemma W/N character sums; `out/charsum_lemmaN.txt`.

Reproduce (from `scripts/`): `python3 j0_certificate.py 4 14 > ../out/j0_certificate.txt`,
`python3 verify_j0_certificate.py 4 14`, `python3 q3r_examples.py 9 27 31 37`, `python3 q3r_examples.py 243`,
`python3 representations.py`, `python3 moments_test.py 211 1009 2017 4001`, `python3 charsum_lemmaN.py 1009`.

## AGY check (for novelty_log.md)

Source: AGY, arXiv:2510.15332 v2 (30 Sep 2026), Des. Codes Cryptogr. 94 (2026), Paper 217, as recorded verbatim in the
wave-59 reviews (re-extracted three times on 2026-12-13) and in novelty_log.md; not re-downloaded for this note.

- **Thm 1.2** (q odd; < c0 log q conics never block), **Thm 1.3** (char > d; boundedly many curves of degrees
  2..d never block for q large), **Thm 3.1** (bounded total degree, reflexive components of degree ≥ 2 ⇒ not
  blocking for q large; no parity hypothesis in the statement, q odd is the §3 standing assumption; the proof gives a
  positive proportion Π 1/d_i of skew lines), **Thm 1.4** (≍ c_d log q curves of degree d block; explicit family =
  translates y = x^d − α).
- **Already treated by AGY, not claimed in note.md:** H_{s,t}^{(e)}-invariant sets with e and t bounded (they lie on
  ≤ Ce + 3 reflexive curves of degree t plus V); also t bounded with every curve met filled to a fixed fraction θ
  (≤ C/θ curves). Corollary C restricted to these cases is only an effective form.
- **Beyond AGY (the only claims):** e → ∞ with unboundedly many curves met, or t → ∞; asymptotic in p prime with
  explicit constants (Theorem B, B♭, Corollary C, Theorem D, Theorem R*). AGY's statements need bounded total degree
  and their proof's proportion Π 1/d_i → 0; AGY contain no torus, subgroup, invariance or moment statement.
- **Novelty wording:** the explicit constants κ(C), P1(C), δ(C) and the threshold p ≥ e^80 are not found in the repo /
  literature read; the theorems themselves are the wave-59 torus results already logged (W59-S1-torus and successors).
- **Citation:** note.md cites AGY in §2 and in the references, with the comparison table (bounded e and t = AGY).

## TRIED_LOG entry draft

```
### W60-torus-note — Split-torus-invariant (1..C)-sets with unbounded index: self-contained note, explicit constants
- **Wave / dir:** wave 60, notes/research/2026-12-13_wave60_torus_note (note.md, memo.md)
- **Direction:** NO (structured class, Strategy 1), restricted-class write-up
- **Method & exact parameters:** rewrite of W59-S1-torus (memo, deepen, deepen2) with all review edits; Lemma M1
  descent simplified (rho in L(sigma)); Lemma W(W4) recounted; Corollary C and Theorem R* made explicit by an exact
  cellwise certificate (1264 rational cells per C, exact Taylor bounds, valid polynomials x-1 and
  +-prod_{r in R}(x-r)), giving kappa(C), P1(C), xi(C), delta(C) = xi/(C(C+1)); exact witness laws at j0-1;
  independent checker (Newton differences + Sturm counts). Theorem D with explicit p >= e^80. Tests: Theorem B at
  p = 211, 1009, 2017, 4001 ((s,t) in {(1,3),(1,4),(2,5),(1,6)}, e <= 16, 136 runs); Lemma N sums at p = 1009;
  q = 9, 27, 243 and p = 31, 37 two-curve sets; tame-representation widths at q = 9, 27, 243.
- **Outcome:** Solid: j0(C) = 4, 4, 4, 4, 6, 6, 6, 6, 8, 8, 8 (C = 4..14), exact both ways; Corollary C explicit
  (kappa(4) = 1.20e-3, kappa(7) = 6.87e-5, kappa(14) = 6.24e-7; C = 4, t = 4, e = 1 needs p >= 4.552e10); Theorem R*
  explicit (delta(4) = 1.5e-3, delta(7) = 2.8e-4, delta(14) = 8.6e-6); Theorem D for p >= e^80. Data: max
  |M_j/mu^j - 1| (j <= t) = 0.015 (j=3), 0.042 (j=4) at p = 4001; degenerate Lemma-N sums |T|/p = 0.93-0.99,
  non-degenerate |T|/(D sqrt p) <= 0.18. q = 27: H_{1,3}, H_{1,5}, H_{2,5} two-curve sets are (1..4)-sets; at
  q = 243 only H_{1,3} stays; failing step = Lemma M1 (p | t: finite branch point lost, index-2 monodromy), tame
  representations of the H_{1,3} group have width >= 11 (q = 27), >= 83 (q = 243). AGY cited; bounded e, t not
  claimed.
- **Why it stopped:** finished as a write-up; the class is restricted and the bridge from general (1..C)-sets (S2-AI,
  equivalent to NO_C) is untouched. ROUTE TO PROOF: no.
- **Untried variants:** sharper cells near the tight points (C = 11 has kappa 4.7e-7) or LP-optimised valid
  polynomials to enlarge kappa(C); include Prop. B+ and the t = 2, 3 LP (Theorems E, F) with exact certification;
  external review of note.md.
```
