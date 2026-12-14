# Adversarial review: W49-exact-cubic-richness

Reviewer: independent reviewer, 2026-12-13. Budget: about 35 min, 1 core, nice 19 (stabiliser plus exact-scan runs about 6 CPU-min).

The reviewer's code is independent: its own GF(p) linear algebra, stabiliser search (frame method pruned by line-load signatures), form action by interpolation, eigenspaces, brute-force enumeration of P^{k-1}, and the line-component test. It does not import pgcore/curves/hyperacc. It lives in scratch space (`indep.py`, `t1.py`, `t2.py`, `t3.py`) and is not stored in the repo. I edited no other file and committed nothing.

## Independent checks run

| claim | reviewer result | verdict |
|---|---|---|
| Stab(S) for p23 s53 = D4 (order 8: 1, 2⁵, 4²) | order 8, orders 1, 2⁵, 4² | CONFIRMED |
| Stab(S) for p37 s77 and p43 s101 ≅ PSL(2,7) (orders 1, 2²¹, 3⁵⁶, 4⁴², 7⁴⁸) | same, for both | CONFIRMED |
| p83: exact max over invariant cubics = 27, \|E\| = 96, order-3 family dim 4 | 19 order-3 subgroups, eigenspaces dim 4 (plus an order-19 dim-1 family); max m* = 27, \|E\| = 96, no line components | CONFIRMED |
| p137: Stab order 219, every family exact, max < 28 | Stab order 219 (1, 3¹⁴⁶, 73⁷²); families: one order-3 class (dim 4), one order-73 class (dim 1, the norm cubic, 0 points). **Exact max m* = 24** (\|E\| = 132–156) | CONFIRMED, and sharper: 24 = 0.175p |
| p109: Stab order 63, all families exact, max 30 | Stab order 63 (1, 3⁴⁴, 7⁶, 21¹²); families dim ≤ 4; max m* = 30 on a smooth cubic with \|E\| = 126 | CONFIRMED |
| p107: Stab order 381, max 27 | not rerun: my stabiliser search was too slow at s = 381 with a transitive-type group, so I stopped it | UNCHECKED |
| Klein: p43, the unique G-semi-invariant quartic has 80 = \|K(F_43)\| points, all in S; no invariant cubic | dim-1 joint semi-invariant quartic, semi-invariant under all 168 elements; m* = raw = \|E\| = 80; no semi-invariant cubic; standard x³y+y³z+z³x has 80 points | CONFIRMED |
| Klein: p37, invariant quartic has 56 points all in S; standard model has 38 | 56/56/56; standard model 38 | CONFIRMED. Consistent with theory: 37 ≡ 2 mod 7, so the standard model has p+1 = 38 points (Frobenius permutes the three factors of Jac ~ E³), while the twist has 38 + 3·6 = 56 (4p = 6² + 7·4²) |
| p23 quartic: m* = 32, \|E(F_23)\| = 48, no line component, semi-invariant under all of Stab(S) | 32, 32, 48, 0 line components; semi-invariant under all 8 elements | CONFIRMED |
| p23: quotient v² = B² − 4A has 32 points | 32 | CONFIRMED |
| p23: the quartic is determined by S ∩ E | the quartics through the 32 points form a 1-dim space, so F is unique | CONFIRMED (extra) |
| Lemma OB arithmetic: p59 (N = 15) → 47.5, p137 (N = 219) → 63.6 | 47.5 and 63.65 | CONFIRMED |
| W − max RG list | recomputed from summary.txt: matches the memo | CONFIRMED |
| char-3 calibration (q = 9, 27) | not rerun. The values are classical: the Hermitian curve has 28 points over F_9, y z² = x³ has q+1 = 28 points, and the Baer-subplane bound 9 ≤ \|E ∩ E^σ\| is consistent | PLAUSIBLE (not independently computed) |

## Per-claim verdicts

1. **Lemma 1 (invariant-family reduction): SOLID.** Trivial. The F_p-rationality of λ is automatic for F over F_p. The conjugacy reduction is correct, and I re-derived it with brute-force conjugation. Curves defined only over F_{p^k} have ≤ d² rational points, which is negligible.
2. **Lemma B: SOLID.** Bezout.
3. **Lemma OB: CORRECT but CLASSICAL. Relabel it.** The inequality m² ≤ s·m/N + d²s(N−1)/N is exactly **Corrádi's lemma** (K. Corrádi 1969; see e.g. Jukna, *Extremal Combinatorics*, Lemma 2.1), applied to the N Stab-translates of E, which are m-subsets of S with pairwise intersections ≤ d². The derivation (Σr = Nm, Σr(r−1) ≤ N(N−1)d², Cauchy–Schwarz) is right, and so is the asymptotic "index ≤ C/δ + o(1)". The memo's §8 lists "Lemma OB, as used here" under "not found in the repo / literature read". That has to go: it is a textbook lemma applied in the obvious way. Corrádi is cited nowhere in the repo.
4. **§4 certificates (Lemmas 1 + OB): SOLID as stated.**
   - The logic holds. If a curve escapes the exact families, its stabiliser H is an R_p-group, so |H| ≤ |G|_{R_p}.
   - Cosmetic issues:
     - The p193 row lists "max over exact families < 39", while the witness has 193 on a cuspidal cubic found in a random family. Say this.
     - The p73 row's "certified max 90" is the attained exact value, not an OB bound.
   - The bounds are weak (0.46–0.80p) and say nothing about the 0.2–0.4p range that matters.
5. **Exact maxima (§2): CONFIRMED where checked** (p83, p109, p137; p137 is sharper than claimed).
   - summary.txt prints p137 as "0 (0) … 0/0 on \|E(F_p)\|=0, ord 73, dim 1 single". That is a threshold artefact and reads as if the best curve were the empty norm cubic. Replace it with the true maximum, 24.
6. **"Curve richness comes from the stabiliser, not from extra algebraic structure": OVERSTATED.**
   - Only curves with a nontrivial stabiliser in Stab(S) were scanned with useful sensitivity. Saying "the best curve is invariant" is therefore partly tautological.
   - Non-invariant absolutely irreducible cubics with 0.2p to ~0.5p points are not excluded:
     - the general 7-net scan is blind below ~0.5p;
     - Lemma OB only reaches 0.46–0.80p, and gives nothing for G216 at p97 and p139 or for torus_3 at p127.
   - The defensible statement: "among cubics with nontrivial stabiliser in Stab(S), witness richness matches random orbit unions (RG); non-invariant cubics are bounded only by OB/Corrádi at 0.46–0.8p and are otherwise unexamined below ~0.5p."
7. **"The 0.3p fraction dies with p": OVERSTATED (DATA + HEURISTIC).**
   - The numbers are right: 8/8 → 6/12, RG 15/16 → 8/24.
   - But there are only two non-K_r bands, n = 20, and no non-K_r witness above p = 139. The p141–200 band is 6/6 (all K_r).
   - The decline is a threshold artefact: absolute maxima are flat (27–45), fm is flat (26–34), and the threshold 0.3p grows.
   - Say: "decreases from 8/8 to 6/12 between the two bands; consistent with a flat absolute maximum at the first-moment/RG level". Do not say "dies".
8. **Controls: acceptable, but they need labels.**
   - RG are random unions of Stab-orbits and are **not** (1..C)-sets. They control for symmetry, not for the load constraint. Say so explicitly.
   - The U and K "invariant" columns scan U/K on families invariant under elements of the **witness's** stabiliser, which does not stabilise U or K. These are arbitrary low-dimensional curve families, not a symmetry-matched control. Label them, and keep the U/K rows of the fraction table driven by the general scan (or say that they mix both).
9. **p73 Hesse 90/90, p103 45/117: CONSISTENT** with W46 and the parallel p103 memo (not re-derived here). The memo correctly flags p103 as a partial repeat.
10. **Klein quartics at p37, p43: CONFIRMED** (see table). The identification with the Klein quartic rests on classical uniqueness of the PSL(2,7)-invariant quartic, and the memo says so.
    - The analogy "quartic analogue of the p = 73 Hesse cubic" is fine.
    - Novelty: these sets were built as Klein-group SAT solutions (W16 header "invariant under klein"). Containment of the invariant quartic is a natural observation, not deep. Keep the wording "not found in the repo".
11. **p23 D4 decomposition: CONFIRMED.**
    - The irreducibility argument is adequate.
    - Smoothness over F̄_p is still unchecked, and the memo says so. Note that the genus-1 quotient implies the cover is not birational to it, which is consistent.
12. **Cost estimate for exact general-cubic certification (~10¹⁴–10¹⁵): PLAUSIBLE.** Order of magnitude only.
13. **Repeat check (TRIED_LOG / BARRIERS_INDEX).**
    - This is a legitimate execution of the W46-curve-incidence-test untried variants (exact cubic richness at p ≥ 59, quartics at p ≥ 29, the p23 quartic).
    - The memo correctly lists its partial repeats: W46, W33-synthesis, W21, W31.
    - The "Why it stopped" line correctly points to the existing "bounded loads ⇒ structure" barrier (W30-dichotomy, W33 S\*, W44 T2) rather than claiming a new barrier.
14. **Hygiene.** No build directory left. Files are confined to the lead directory. The memo labels SOLID / DATA / HEURISTIC adequately, apart from items 3, 6 and 7.

## REQUIRED edits

- **R1.** Relabel Lemma OB as Corrádi's lemma applied to Stab(S)-translates (classical; cite Corrádi 1969 / Jukna Lemma 2.1). Remove it from the §8 novelty list and the TRIED_LOG "not found" wording. Keep "SOLID".
- **R2.** Rewrite the headline / Verdict / §8.1 / TRIED_LOG claim "curve richness is symmetry, not extra structure". Restrict it to cubics with nontrivial stabiliser in Stab(S), and state explicitly that non-invariant cubics between ~0.2p and the OB bound (0.46–0.80p; none for G216 p97/p139 and torus_3 p127) are not examined.
- **R3.** Replace "dies with p" (verdict, §3, §8.2, TRIED_LOG, lead summary) with "decreases from 8/8 to 6/12 across two bands (n = 20; no non-K_r witness above p = 139)". Add that this follows from flat absolute maxima (27–45) against a p-proportional threshold.
- **R4.** For p137, record the exact maximum **24 (= 0.175p)**, independently confirmed by review, in place of "< 28". Fix the misleading summary.txt row ("0 (0) … ord 73, dim 1") in the memo text or with a footnote.
- **R5.** Label the controls. RG are not (1..C)-sets, so they control for symmetry only. The U/K "invariant (exact fam.)" values are scans on the witness's families, not symmetry-matched.
- **R6.** In the §4 certificates, note that p73's 90 and the K_r rows are attained values, not OB bounds. Note that the p193 "< 39" exact-family value coexists with the 193-point cuspidal cubic found in a random family.
- **R7 (minor).** Add one line to §5 saying that 38 = p+1 for the standard Klein model at p = 37 is expected (37 ≡ 2 mod 7), and that the twist count 56 = 38 + 3·6 matches 4·37 = 6² + 7·4².
- **R8.** Mark p107's "fully exact, 27" as not independently reproduced (review stopped for time). p109 (30) and p137 (24) were reproduced.

## GO / NO-GO

- **NO-GO as a route to proof.**
- **GO as a data record**, after R1–R8. The data is mostly correct and partly sharper than claimed: p137 has exact max 24, and p83 and p109 were reproduced. The quartic/Klein and p23 findings are confirmed.
- Nothing here gives "bounded loads ⇒ curve structure", and Lemma OB/Corrádi is empty for asymmetric sets.

SURVIVES AS ROUTE TO PROOF: no — the data confirm only that, among curves with nontrivial stabiliser, curve richness matches random orbit unions; non-invariant cubics below ~0.5p are unexamined, Lemma OB is classical (Corrádi) and empty for asymmetric sets, and both forcing and forbidding curve richness are vacuous or NO-equivalent (W46 union lemma, W33 S*).
