# Review: W32-mobius-helfgott (adversarial)

Scope: memo.md, scripts/, data/. Independent check script kept outside the repo (scratch). Compute: a few CPU-seconds, 1 core, nice 19.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | Prop 1: lines through neither A nor B ↔ Borel Stab(∞) ≅ AGL(1,q), load identity | **CONFIRMED** | Re-derived: in affine coordinates with A, B the vertical/horizontal points at infinity, these lines are y = mx + c, m ≠ 0, i.e. t ↦ mt + c; count (q²+q+1) − (2q+1) = q² − q. φ_L(∞) = ∞ checked. Data 702/702 etc. matches the outputs. |
| 2 | Prop 2: PGL(2,q) ∖ B ↔ nondegenerate conics through A, B (Steiner), N(g) = \|S ∩ C_g\| | **CONFIRMED** (classical) | Counts q³ − q² both sides. Tested 60/60 per set in the outputs. |
| 3 | Prop 3: F₁ = m(q−1)², F₂ = (q−2)P₂, F₃ = T₃ − Σ_B n(n−1)(n−2) | **CONFIRMED independently** | Own code (full enumeration of PGL(2,q), random point sets, q = 5, 7, 7, 11, 13): all three identities hold exactly, plus \|B-graphs\| = q(q−1). They are identities for every S (no cap hypothesis needed), which supports "order ≤ 3 carries only line/pencil data". |
| 4a | Borel classes dense ⇒ trivial tripling; SL₂ product theorems inapplicable | **CONFIRMED, wording** | \|X³\| ≤ \|B\| ≤ \|X\|/δ is right. "O(1)-approximate group" should read "small tripling" (an approximate group in the Tao sense also needs symmetry/covering). "Growth in the affine group is equivalent, up to constants, to sum-product" overstates: say "is governed by sum-product-type estimates". Rudnev–Shkredov arXiv:1812.01671 checked: the title is "On growth rate in SL_2(F_p), the affine group and sum-product type implications". The citation is correct. |
| 4b | Quasirandomness: threshold sets of density ≥ p^(−1/3) satisfy X³ ⊇ PSL | **NEEDS FIX** | Gowers/Nikolov–Pyber is stated for PSL(2,p) (D = (p−1)/2). X ⊂ PGL(2,p) can sit mostly or entirely in the non-PSL coset. The correct statement: if X ∩ gPSL has relative density ≥ (2/(p−1))^(1/3) in its coset, then (X ∩ gPSL)³ is a full coset g³PSL. The conclusion ("product theory says nothing at constant density") survives. "Density < p^(−1/3) only from t → ∞" relies on the Poisson model of conic loads, so it is **heuristic**, not solid. |
| 4c | Helfgott/BGT/Pyber–Szabó trichotomy; subfield case only over F_{p^k} | **CONFIRMED** (standard, cited from memory; acceptable) | |
| 5 | Growth data table | **CONFIRMED against data** | q = 47 (92; 85.9/86.5; 1127/1127), q = 37 (126; 102.9/106.1), q = 27 (27; 25.1/24.8; 461/457) match growth.out line for line. |
| 6 | F₄ z-scores: "only the classical (1,4)-sets at q = 9 deviate" | **INACCURATE** | moments table: p = 19 frame 0 has z = +3.0, the same magnitude as Baer (−3.0). The "no prime/composite pattern" conclusion still holds; the sentence must be corrected. |
| 7 | Prop 5 (Baer frame at q = 9): M is a permutation matrix of an F₃-affine, non-F₉-affine σ; loads {0,1,3} | **CONFIRMED** | Re-derived: a non-Baer point lies on exactly one Baer line, so each of the other 9 lines through A has exactly 1 point of π₀. The image of F₃² under an F₉-linear change of frame is an F₃-subspace. A line meets it in an F₃-affine subspace of size 0, 1, 3 (9 would make σ F₉-affine). Counts 24 + 36 + 12 = 72 = \|B\|. |
| 8 | At primes, additive ⇒ affine bites only in the Rédei case \|S\| = p + \|S ∩ AB\| | **CONFIRMED** (classical) | |
| 9 | ROUTE TO PROOF: no | **AGREE** | No object of intermediate size; the Borel side is sum-product (W30-sumproduct, TRIED_LOG line ~1790), and the conic side is unconstrained beyond order 3. |

Repeat check: no TRIED_LOG or BARRIERS_INDEX entry on Möbius, Helfgott or SL₂ product theorems. The nearest entries are W30-sumproduct and W30 Theorem PS (PGL(2,q) on a conic, a different object). **Not a repeat.**
Hygiene: no absolute paths and no tooling mentions in memo.md, scripts or data. Labels are present throughout. The novelty wording ("not found in the repo / literature read") is appropriately hedged.
Cross-reference: the memo cites W31-directions and W31-ultra-approx. Their directories exist, but TRIED_LOG has no W31 entries yet.

## REQUIRED edits (before commit)

1. Thm 4(b): restate per coset of PSL(2,p) ("if X ∩ gPSL has relative density ≥ (2/(p−1))^(1/3), then (X ∩ gPSL)³ = g³PSL"). Label the sentence "density < p^(−1/3) only from t = t(p) → ∞" as **heuristic** (Poisson model). Make the same change in the TRIED_LOG draft ("SOLID (assembled)" → "SOLID (a, c); (b) solid per coset, tail statement heuristic").
2. Thm 4(a): replace "O(1)-approximate group" with "set of small tripling", and "equivalent, up to constants, to sum-product" with "governed by sum-product-type estimates". Update the Rudnev–Shkredov note: the arXiv ID and title were verified (arXiv:1812.01671).
3. §3 data sentence and the TRIED_LOG outcome bullet: add that p = 19 (frame 0) also has z = +3.0, so the deviations are not confined to the q = 9 (1,4)-sets. The "no prime/composite pattern" conclusion is unchanged.
4. Commit together with (or after) the W31 TRIED_LOG entries, or cite the W31 lenses by directory name, so the W31-* labels resolve.

## GO / NO-GO for commit

**GO**, conditional on the 4 edits above. The edits are textual. No result is overturned and no rerun is needed.

SURVIVES AS ROUTE TO PROOF: no — the Möbius dictionary puts the cap hypothesis on the solvable Borel AGL(1,q) (dense, trivial tripling, sum-product territory already covered by W30) and its PGL(2,q) extension is conics, unconstrained beyond third moments (Prop 3 independently verified); no intermediate-size non-solvable approximate subgroup arises.
