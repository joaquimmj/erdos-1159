# Adversarial review — W38-pencil-uniform-c4

Reviewer: independent re-derivation, independent code (own GF(q)/PG(2,q) builder, totalizer cardinality encoding
via pysat, own symmetry scheme, CaDiCaL 3.1.0 + drat-trim), repo cross-check (TRIED_LOG, BARRIERS_INDEX,
waves 1, 31, 33, 34). One core, nice 19, about 17 CPU-minutes. Reviewer scratch code is outside the repo
(scratchpad `rv38/pg.py`, `u3.py`, `an.py`); nothing else in the repo was edited.

## Verdict: NO-GO as a route to proof. The certified data at q = 7 and 8 are solid. Several labels are wrong (one "refuted", two novelty claims) and need correction before the TRIED_LOG entry is filed.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 2.1 | Window; U3 ⇒ O ∈ S, s = 2q+3 for q ≥ 7 | **CONFIRMED** | Re-derived: 3q+3 > upper end ⇔ 4q²−20q−8 > 0 ⇔ q ≥ 6. |
| 2.2 | D = t2+t3 = 3q+1; 2q off-pencil defects; t3 = d3+q+1; 3t4 = q²−d3; t1 = q²−2q−t4 | **CONFIRMED** (re-derived from off-pencil moments; checked on q = 4, 5, 9) | The identity 8D = 24q+9−(2s−4q−5)² is **W1-A03-T1** and must be cited there. |
| 2.3 | Mean-uniform pencils at every P ≠ O (a'_4 = 2a'_1+a'_2 etc.) | **CONFIRMED** (re-derived; every point of my q = 4, 5, 9 models and the lead's q = 5 set) | |
| 2.4 | 3 ∤ q ⇒ δ(P) ≥ 1 for P ≠ O; Σ_{L∖O} δ = 2q; e(m) ≥ 1, Σe = 2q; δ = 1 load rule | **CONFIRMED** | This is the W1-A03-T1 / W1-A05 mod-3 pencil identity, specialised. Cite W1-A03-T1 as well as W28-p1 / W1-A05. |
| 2.4 | Σ(δ−2)² = 2q² | **WRONG (arithmetic)** | Σδ² = 6q² and Σδ = 2q(q+1) are right, but there are q²+q points P ≠ O, so Σ(δ−2)² = 6q² − 8q(q+1) + 4(q²+q) = **2q² − 4q**. Checked: q = 4 → 16, q = 5 → 30, q = 9 → 126 (the memo's formula gives 32, 50, 162). |
| 2.5 | F_3 dual reformulation (a)–(c); N2 ≡ 1 + q·g automatic | **CONFIRMED** | Re-derived the congruence: Σ_{ℓ∋x}G = q·g(x) + Σg, with Σg = q+2 from (b). Wording problem: "|supp g| = 2q carries the content" is wrong, because \|supp g\| = 2q follows from (a)–(c) through the moments and is not an extra constraint. The blocking-set remark ("2q is one above Jamison") is fine but has no force. |
| 2.6 | General D(m) = 2q − R/2 + Σ C(n_b−1,2) with D(m) = #lines hit | **CONFIRMED** (with the convention C(−1,2) = 0) | |
| 2.6 | "The lens's D(m) = 2p − R(m)/2 is refuted as stated" | **LABEL WRONG — WITHDRAW** | The lens comes from W33-synthesis §2, which defines **D(m) = #{b : F(m,b) ∈ {2,3}}**, the number of *defect* lines of slope m. It is not the number of lines hit. Under that definition the identity is correct for every slope in U3 (re-derived for both kinds of slope: 2q − R/2 = e(m)), and it is **exactly** the lead's R(m) = 4q − 2e(m). The memo redefined D(m) and then "refuted" its own reading. 2.6 restates W33's identity in U3; it does not refute or correct it. |
| 2.6 | "All n_b ≤ 2 never happens in U3 for q ≥ 7" | **GAP** | t4(m) ≥ (q − 2e(m))/3 only gives this when e(m) < q/2. A slope with every line of affine load ≤ 2 needs e(m) = q, and that is not excluded (q = 5 already has e = 4). The point is moot once the "refuted" label is withdrawn. |
| 2.6 | Fourier form; Â = 0 on the vertical ray | CONFIRMED | Re-derived Σ_{t≠0}\|Â\|² = q(R+2q) − 4q² = 2q(q−e). |
| 3.1 | Symmetry schemes A and B valid | **CONFIRMED** | Stabiliser (x,y) ↦ (ax, by+cx+d): it acts on x = 0 as y ↦ by+d and on slopes as m ↦ (bm+c)/a, so after b, d are fixed it is still sharply 2-transitive. I used scheme B independently. |
| 3.2 | q = 7 U3 UNSAT (DRAT) | **CONFIRMED independently** | Own encoding (totalizer) + scheme B: UNSAT in 0.15 s, drat-trim `s VERIFIED` (cnf sha256 prefix 495cc6a61265eece). The run without symmetry breaking did not finish in 400 s. |
| 3.2 | q = 8 U3 UNSAT (DRAT) | **CONFIRMED independently** | Own GF(8) (x³+x+1), scheme B: UNSAT in 3.7 s, drat-trim `s VERIFIED` in 3.1 s (sha prefix 14cb8a9b776669ad). The lead's 81 s came from scheme A. |
| 3.2 | U3 SAT at q = 4, 5, 9; lead's q = 5 set, q = 7 U23 set, q = 11 C = 5 set valid | **CONFIRMED** | My own solver found models at q = 4, 5, 9 and a C = 5 model at q = 11. The lead's prime-q set files re-checked with my plane: loads, pencil and t-profiles all match the memo. |
| 3.2 | q = 11 U3 undecided | CONFIRMED undecided | Scheme B, 240 s: no verdict. |
| 3.2 | q = 13 excluded by c(PG(2,13)) = 5 | OK | Repo: compute/pg13_final. |
| 3.2 | "q = 27 positive control not found" | **MISLABELLED** | Nothing in the repo shows that a U3 set exists at q = 27. The known q = 27 cap-4 set is the two-graph (shape B) set of W25/W33, not U3. So this is not a positive control, and its failure says nothing about solver strength. Relabel it as "U3 at q = 27: unknown". |
| 3.2 | C = 5 analogue false at p = 11 | CONFIRMED, **REPEAT** | W33-synthesis already reports shape A SAT at (11,5) ("the C = 5 analogue is false at p = 11"). Shape A is U3m1 with the exceptional line of load 1. Cite W33. |
| 3.2 | U3m1 UNSAT at q = 7 | not re-run; plausible | Partial repeat: W33 had shape A UNSAT at (7,4) without proof logging. The DRAT certificate here is the new part. |
| 3.2 | No repo witness has a U3 point (61 sets); five q = 9 sets have U23 points | Consistent with `out/profiles.txt` (61 entries) | Not independently recomputed. |
| 4 | Rédei / LS: non-linear f ⇒ \|D_f\| ≥ (p+3)/2; Gács gap | CONFIRMED (standard) | |
| 4 | "Rédei bounds ν ≤ (p−1)/2" | **OFF BY ONE** | \|D_f\| ≥ (p+3)/2 gives ν ≤ (p−3)/2, as in BARRIERS_INDEX row 63 (W31-directions). The needed lower bound ν ≥ (p−1)/2 is stated correctly. |
| 4.1 | Undetermined ⇔ every component of G_m unicyclic; 2^{#comp} splits | **CONFIRMED but NOT NEW** | This is W34 (2026-12-12_wave34_c3_direction_load_tradeoff) **Lemma 3(b)**, with the same proof by orientations. The memo's novelty claim must be withdrawn. |
| 4.2 | ν ≤ p/2 + 5 | True but **vacuous** | It is weaker than Rédei's ν ≤ (p−3)/2. Do not label it as a lemma of any strength. |
| 4 | Rédei polynomial shape (T^p−T)K³E with deg E ≤ 2e(m) | CONFIRMED | Instance of W16-nearcube / the "2/3 barrier" (BARRIERS_INDEX row 8). The memo already says this. |
| 5–6 | Variants and distance to the general problem | Reasonable, heuristic | Agreed: U3 is a zero-variance pencil profile and covers a negligible part of the problem. |
| — | Heuristic: "the q = 7, 8 obstruction is mod-3 counting" | Unsupported, as labelled | My scheme-B runs close q = 7, 8 in under 4 s, yet q = 11 stays open for 240 s. That is consistent with the heuristic but does not establish it. |

## Literature and repeat check
- **Repeat, partial.** W33-synthesis §2 is the same "pencil-uniform subproblem at the window centre" lens: the shapes
  A/B, the per-direction identity, the Rédei/Gács direction spectra, the C = 5 falsity at p = 11, and an uncertified
  UNSAT at q = 7. TRIED_LOG W33-synthesis untried variant (2) is exactly this lens. W38 **does not attempt its main
  item**: certified shapes A/B for p = 11..23. It switched to U3 (a different shape, s = 2q+3) and certified only q = 7, 8.
- W34 c3 Lemma 3 already contains Lemma 4.1. W1-A03-T1 already contains 2.2's identity and the mod-3 pencil
  identity. W31-directions already contains the "ν ≥ (p−1)/2 needed, circular" barrier.
- New: the U3 structure package (2.3 everywhere-mean-uniformity, the F_3 dual form 2.5), and DRAT certificates for
  U3 at q = 7, 8 (and U3m1, U34 s = 17, U23-all-2 at q = 7). None of it uses primality, as the memo itself says.
- No arXiv search needed beyond this: the tools invoked (Rédei, Lovász–Schrijver, Gács, Jamison, Brouwer–Schrijver)
  are standard and used correctly, apart from the off-by-one above.

## Hygiene
- The memo and the summary are consistent. "61 witnesses" (summary) and "60+" (memo) are compatible.
- The sat_results.txt header says scheme A is the default. OK.
- Reproducibility: CNF sha prefixes are recorded. DRAT files are not stored (fine, given they are re-derivable).
- No git activity and no edits outside the directory, as claimed.

## REQUIRED edits
1. **Withdraw "Refuted: the lens's D(m) = 2p − R(m)/2"** (§2.6, §7, the summary, the TRIED_LOG draft). Replace it with:
   "With W33's definition D(m) = #{lines of slope m with affine load in {2,3}}, the identity holds for every slope in
   U3 and is equivalent to R(m) = 4q − 2e(m). The memo's alternative D(m) = #lines hit needs the binomial
   correction." Drop or flag the unproved claim that "all n_b ≤ 2 never occurs for q ≥ 7" (it needs e(m) < q/2).
2. **Fix §2.4: Σ(δ−2)² = 2q² − 4q** (not 2q²).
3. **Withdraw the novelty claim for Lemma 4.1.** It is W34-c3 Lemma 3(b). Cite it.
4. Fix "Rédei bounds ν ≤ (p−1)/2" to **ν ≤ (p−3)/2**. Label Lemma 4.2 vacuous, since it is weaker than Rédei.
5. Cite **W33-synthesis** as the origin of the lens (pencil-uniform subproblem, per-direction identity, C = 5
   at p = 11, shape A UNSAT at q = 7 uncertified). Mark the C = 5 item as a repeat. Record in the TRIED_LOG draft that
   W33 untried variant (2), certified shapes A/B for p = 11..23, remains **untried**.
6. Cite **W1-A03-T1** for 8D = 24q+9−(2s−4q−5)² and the mod-3 pencil identity (§2.2, §2.4).
7. Relabel q = 27 from "positive control not found" to **"U3 at q = 27: existence unknown (no known U3 set; the
   known q = 27 cap-4 set is shape B)"**.
8. §2.5 wording: \|supp g\| = 2q is a consequence of (a)–(c), not an extra constraint.
9. Optional: record that scheme B closes q = 8 in 3.7 s (the reviewer's run) against 81 s for scheme A. q = 11
   remains undecided under scheme B in 240 s.

## GO / NO-GO
NO-GO as a proof route; GO for filing in TRIED_LOG once edits 1–8 are applied. The solid content is a
characteristic-blind structure theory for one zero-variance pencil profile, plus small-q DRAT certificates. No step
uses primality, and the direction-spectrum tools give only upper bounds on ν, as W31 and W33 already found.

SURVIVES AS ROUTE TO PROOF: no — U3 is a single zero-variance pencil profile, its structure theory is characteristic-blind, the direction-spectrum step only upper-bounds ν (a repeat of W31/W33/W34), and the certified exclusions stop at q = 7, 8 (q = 11 is undecided, also in the reviewer's 240 s run).
