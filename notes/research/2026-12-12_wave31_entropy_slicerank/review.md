# Review of W31-entropy-slicerank (adversarial)

Scope: `memo.md`, `scripts/`, `data/`. Checked against BARRIERS_INDEX.md and TRIED_LOG.md, with arXiv
sources re-read and independent code: own field and plane construction, own rank and F_2-nullspace routines,
own Ruzsa and pair-MI code, about 6 CPU-minutes at nice 19 on 1 core. The reviewer scripts are not committed;
they are not needed to reproduce the memo.

## Independent re-computations

* **The 15 sets.** All are (1..C)-sets with the stated q, s, C (own plane construction from coordinates).
  The field polynomials in `plane.py` give fields: every nonzero element has an inverse.
* **Two conics.** x² = yz ∪ x² = yz + z². They meet in exactly 1 point, the union has k = 2q+1 and max load
  ≤ 4 for q = 5..37, including 9, 25, 27. At q = 5 the max load is 3. Confirmed.
* **Ambient T1 flattening rank** (columns: line vectors plus all-ones):
  * over F_p: 16, 29, 67 at p = 5, 7, 11, equal to (p²+p+2)/2;
  * over Q (proxy F_1000003): N;
  * over F_3: 37 = 6²+1 at q = 9, 217 = 6³+1 at q = 27.

  Confirmed.
* **Restricted ranks (T1, T2)** over F_2, F_3, F_char and F_1000003:
  * cap_q11_C4 full, confirmed;
  * baer_q9: T1 = 7 over F_3 and T2 = 12 over F_2;
  * q9_unital: T1 = 21 and T2 = 27 over F_2;
  * cap_q9_C4: T1 = 17 over F_2.

  These agree with `data/flatten.txt`.
  * **cap_q37_C6 (s = 110) is NOT in `data/flatten.txt`**: `flatten.py` skips s > 90. Recomputed here: full
    rank 110 for T1 and T2 in all four fields, so the claim is true but was untested by the lead.
* **F_2 kernel** of cap_q9_C4 and cap_q27_C4: dimension 1, support S minus {A, B}, and AB is a 2-secant.
  Every 3-secant (16 and 52 of them) passes through A or B. Confirmed.
* **Ruzsa distance over all charts, with matched controls** (random sets also over all charts):

  | set | witness min | random min (all charts) |
  |---|---|---|
  | cap_q27_C4 | 1.914 (next 2.476) | 2.425–2.429 (3 sets) |
  | cap_q29_C6 | 2.231 | 2.221–2.226 |
  | cap_q37_C6 (1407 charts) | 2.457 | 2.449–2.451 |

  The substance is confirmed, but the memo's p = 37 figure (2.460 against 2.454) comes from 300 *sampled*
  charts, not "all affine charts". The memo's random baselines also use 2 sets × 150 sampled charts, which is
  not like-for-like with the all-chart minima of `ruzsa_all.py`.
* **Pair MI (×q), with 20 random controls:**

  | set | witness, O ∈ S | random, mean ± sd | random max |
  |---|---|---|---|
  | cap_q11_C4 | 0.094 | 0.065 ± 0.010 | 0.086 |
  | cap_q9_C4 | 0.202 | 0.081 ± 0.010 | — |

  So the p = 11, C = 4 witness is about 3σ *above* random, outside all 20 controls. This contradicts the
  memo's "at primes it equals or is below the random-set value". The same file `data/pairmi.txt` already
  shows it: 0.094 against 0.055.
* **Literature, arXiv:2604.20233 (current version v3, 28 Aug 2026).**
  * The F_p entropy power inequality is **Theorem 1.1**, with hypotheses log p > k_ε + K_ε and
    k_ε < H(X) < log p − K_ε.
  * **Theorem 1.2 is Tao's torsion-free inequality**, cited from Tao, Thm 1.9. It is not the F_p EPI.
  * Theorem 1.3 needs H_∞(X) ≤ (2/3) log p − K_1, with logs base 2 in the paper. The memo drops the −K_1.
  * There is a v3 revision note (Lemmas 3.6 and 4.3 corrected; Thms 1.3 and 1.4 are unchanged up to
    constants). It does not affect the memo.
  * Tao 0906.4387 and De Boeck–Van de Voorde 2203.16129 match what the memo says about them.
  * An arXiv API search for "slice rank" with "blocking" or "projective plane" returned nothing relevant, as
    the memo says.

## Per-claim verdicts

| claim | verdict |
|---|---|
| E1 items 1–5 | **CORRECT** (re-derived; E1.4 convolution bound P(c) ≤ C/\|S_aff\| holds). Bound in data column for secants is 2 log C, while E1.3 proves log(C(C−1)); harmless (looser) but inconsistent. |
| E1 "every incidence-derived variable is full- or bounded-scale" (lead summary) | **OVERCLAIM.** Counterexample: X uniform on S ∩ (union of t chosen lines through O), t ≈ √q, has intermediate scale. The memo body correctly labels the general principle heuristic; the summary and TRIED_LOG "SOLID: E1" must say "solid for the listed variables only". |
| §1.2 GGK direction ("growth lower bounds only") | **CORRECT in substance; WRONG theorem number** (EPI is Thm 1.1, not 1.2); Thm 1.3 hypothesis missing −K_1; cite version v3. |
| §1.2 Tao entropic Freiman = Barrier F in entropy form | CORRECT; duplicate of W30-sumproduct (flagged by memo). |
| E2 (Shearer) | **CORRECT for the stated line-cover Shearer bound**; the class statement "every Shearer/Kahn/Galvin–Tetali-type bound" is a meta-claim → heuristic, not solid. Overlaps W11-alon664 ("every route needs an entropy bound on N_C"); cross-reference missing. |
| E3 (incidence-only ⇒ field-agnostic) | CORRECT but tautological (theorem from axioms holds in every model); restates BARRIERS rows 15 and 29; not new. GTF(27) (1..4)-set confirmed by row 39. |
| SR1 | **ERROR:** "ρ(X) ≤ \|X\|" is false for tensor rank (a k-tensor on X^k can have rank up to \|X\|^{k−1}). True for slice rank, partition rank and the P \| (Q,R) flattening. Remove "tensor rank" or drop ρ ≤ \|X\| for it. |
| SR2 | **CORRECT as a conditional** ("if the (1..C)-property is used only through the cap"). The lead summary drops the condition ("only uses a hereditary property, so its bound also covers every (k,C)-arc"): a fixed-T diagonal class D_T is hereditary but contains only *subsets* of (1..C)-sets, not necessarily all large arcs, unless diagonality is derived from the cap alone. The unconditional form is proved only for incidence-pattern tensors (Remark 1), heuristic in general. The window computation is right but trivially satisfied (2q+1 > lower end ⇔ √(6q+2.25) > 1.5). |
| Ambient flattening ranks | **CORRECT** (independently recomputed). Overlaps W26-crossdomain mod-p code barrier (1 ∈ C_p, row 35); cite it. |
| SR3 | CORRECT, trivial. |
| SR4 | CORRECT for slice/partition/flattening rank (bound min_ℓ ρ(ℓ) ≤ n+1 uses ρ ≤ \|X\|; inherits the SR1 error if tensor rank is included). |
| Data: flattening ranks full on "every prime witness" (9) | **INCOMPLETE in lead's data** (8/9 computed); true by reviewer recomputation for p = 37. Fix data or wording. |
| Data: Baer/unital deficits list | Incomplete: T2 F_2 deficits (baer_q9 12/13, baer_q25 30/31, unital 27/28) omitted. |
| Data: pair MI "at or below random at primes" | **FALSE for cap_q11_C4** (0.094 vs 0.065±0.010, ~3σ). Must be corrected. Does not change the route verdict. |
| Data: Ruzsa "minimum over all affine charts" for all primes | **WRONG wording** for p ≠ 13, 29 (sampled 300 charts); numbers substantively confirmed by all-chart recomputation. |
| Refuted items ("small doubling", "special Hilbert function", "(1..4) ⇒ F_2 deficit") | CORRECT as data refutations (the last via cap_q11_C4 full F_2 rank, recomputed). |
| Novelty wording | Acceptable ("not found in repo / literature read; probably folklore") once W11-alon664 and W26 mod-p code rows are cross-referenced. E3 should be called a restatement, not a new result. |
| Hygiene | No absolute paths, no tooling or authorship mentions in memo, scripts or data. Stale docstring section numbers (`flatten.py` "section 4.2", `entropy.py` "sections 2-3", `pairmi.py` "section 3.4") and `twoconics.py` docstring "k ≥ 2q−2" (actual claim 2q+1). |

## REQUIRED edits (before commit)

1. GGK: replace "Thm 1.2 (F_p EPI)" by "Thm 1.1" everywhere (memo §0 lens, §1.2, §3 N1, TRIED_LOG draft); state Thm 1.3 hypothesis as H_∞ ≤ (2/3)log p − K_1; cite "arXiv:2604.20233v3".
2. §1.5 and TRIED_LOG: replace "pair MI at or below random at primes" by "at the random level except cap_q11_C4, O ∈ S: 0.094 vs random 0.065 ± 0.010 (20 controls), ~3σ above"; add that a single random control per set has no error bar.
3. SR1: remove "tensor rank" from the list for which ρ(X) ≤ |X| (or state the bound only for slice/partition/flattening rank); propagate to SR4.
4. SR2 and the TRIED_LOG/summary wording: keep the hypothesis "if diagonality on S is derived from the cap alone"; say the unconditional statement is solid only for incidence-pattern tensors and heuristic for general polynomial tensors.
5. E1 and E2 labels: "SOLID: E1" → "SOLID for items 1–5; the 'every incidence-derived variable' dichotomy is heuristic"; "E2 solid for Shearer line cover; class statement heuristic".
6. Flattening data: either remove the `len(S) > 90` skip and regenerate `data/flatten.txt`, or say "8 of 9 prime witnesses (p = 37 not computed)". (Reviewer recomputation: p = 37 full rank 110 in all four fields — may be quoted as review-verified.)
7. Ruzsa wording: "minimum over all affine charts" only for the sets in `ruzsa_all.py`; for others "over 300 sampled charts"; note random baselines are sampled-chart minima (all-chart random minima from this review: q = 27: 2.425–2.429; p = 29: 2.221–2.226; p = 37: 2.449–2.451).
8. Secant bound: use log(C(C−1)) (as proved in E1.3) in text and `entropy.py` column, or explain the 2 log C column.
9. Cross-references: W11-alon664 (entropy bound on N_C) at E2; BARRIERS row 35 / W26-crossdomain (mod-p code, 1 ∈ C_p) at the ambient-rank remark; call E3 a restatement of rows 15/29.
10. §2.3: list the omitted T2 F_2 deficits (baer_q9 12/13, baer_q25 30/31, unital 27/28).
11. Script hygiene: fix stale section numbers in docstrings of `flatten.py`, `entropy.py`, `pairmi.py`; fix `twoconics.py` docstring (2q+1, not 2q−2).

## GO / NO-GO for commit

**GO after required edits 1–7** (edits 8–11 are cosmetic but should be done in the same pass). No claim that
the route verdict depends on is wrong. The errors are a wrong theorem number, one false data sentence, one
false side clause in SR1, and dropped hypotheses and overstated labels in the summary. The barrier analysis
itself survives.

SURVIVES AS ROUTE TO PROOF: no — the entropy and slice-rank arguments either never use blocking (counting, or the cap-only hereditary class) or never use primality (incidence-only), and the prime-sensitive tools (GGK Thm 1.1, entropic Freiman, the p-rank) only give growth lower bounds, which the random-like prime witnesses already satisfy. Independent recomputation confirms this.
