# Review: W54-propO-char3 (adversarial)

Reviewer compute: about 3 CPU-min, 1 core, nice 19. I wrote my own GF(p^r) / PG(2,q) code from scratch (it shares nothing with gfq.py or w54.py) and kept it in the session scratchpad, not in the repo. I edited no file other than this one and committed nothing.

## Independent checks run

| check | q | result |
|---|---|---|
| Two-graph T_σ (e = 1): loads, tangent-degree multiset | 9, 27, 81 | loads 1..4; {1², (q/3)^{2q−2}}: **matches Lemma T3** |
| T_σ with e = 2, gcd(2,3) = 1 | 27 | loads 1..4; {1², 9^{52}}: matches |
| S_A with Q = 9 (x⁹) | 81 | loads 1..10; {1, 9^{160}, 61}: matches Lemma SA0 (61) |
| S_A with Q = p | 25, 49 | caps 6 and 8; origin degrees 13 and 33 = 1 + (q−1)(p−3)/(p−1): matches |
| Bijective centres on **all** smooth Weierstrass models y² = x³ + a₂x² + a₄x + a₆, over all off-curve points | 9 (648 curves), 27 (18954 curves) | bijective centre ⇔ a₂ = 0 and −a₄ a non-square, and then there is **exactly one** centre ((0:1:0)). Ordinary curves: 0 (576 at q = 9, 18252 at q = 27). j = 0 with −a₄ a square: 0 (36 and 351 curves) |
| C3E (i): Prop O at (0:1:0), T₃ | 9, 27, 81 | caps 6, 7, 7; Prop-O points with exactly one tangent: 3, 9, 27 = q/3 |
| C3E (ii): T₉ | 81 | cap 13; 61 points with exactly one tangent |
| Prop O_gen with conic repair (best, random, min-a₀ centres; 3 ordinary curves plus 1 supersingular curve) | 27, 81 (T₃, T₉) | assertions cap ≤ C + 3 + min(\|A₀\|, 2) and ex1 ≥ \|A₁\| held in all 21 runs; \|A₁\| ≥ k·a₁/(q+1) for the best g in every run |
| Prop O_gen with p ≥ 5 | 25, 49 | caps 9 and 12 (≤ C + 5); 11–12 and 25–28 points with exactly one tangent |
| Mean a₁/(q+1) over all curves (Lemma U) | 9, 27 | 0.30–0.53 and 0.43–0.50; consistent (the bound is vacuous at q = 9) |

## Per-claim verdicts

1. **Prop O_gen (a)–(d): CONFIRMED.**
   - Re-derived the load bounds:
     - Lines through O but not in gM_t: ≤ (C−1) + 3 + 0. No R point lies on them, which is a bit sharper than the memo's +1.
     - Lines in gA₀ have load 1.
     - All other lines: ≤ C + 3 + 2.
   - Re-derived the yield: e_M ∉ gT because gM ∩ gT = {O}, so every other line through e_M has load ≥ 2.
   - Re-derived the minimal-subset argument and the 3-transitivity argument for (d).
   - No counterexample in 21 independent runs.
2. **"k-to-1 centres are useless (a₁ ≤ 3)": CONFIRMED.**
   - Tame case: Riemann–Hurwitz gives 3 branch points, so a₁ ≤ 3.
   - Wild case: 1 branch point, so a₁ ≤ 1.
3. **Lemma U: CONFIRMED.** I re-derived the involution a ↦ κ − e − a. It has ≤ 4 fixed points, so there are ≤ (n+4)/2 non-unisecants through e, and Σ_O a₁(O) = U·q. The memo credits the count to W52 Prop F step 1, which is correct.
4. **Theorem E′: CONFIRMED** (Lemma U + Prop O_gen (b)–(d)).
5. **Corollary BB′: CONFIRMED modulo the citation.**
   - arXiv 1508.06020 is Bishnoi–Clark–Potukuchi–Schmitt, "On zeros of a polynomial in a finite grid", which re-proves results of this kind. The original result is Blokhuis–Brouwer, Bull. LMS 18 (1986).
   - Where both apply, BB′ is weaker than W52's Cor BB: it gives (2 − 2δ)q at C + 5 against (2 − δ)q + 2 at C + 3.
   - At q = 3^r, Fact B3 actually gives the W52-strength form (C + 3, (2 − δ)q + 2) on the supersingular cubic. The memo does not say this (optional edit).
6. **Fact B3: CONFIRMED.**
   - The proof is elementary and correct: h' = a₄ ≠ 0, so h is squarefree; x³ + a₄x has trivial kernel; |E(F_q)| = q + 1.
   - My census is **stronger** than the memo's. The memo checked only 2–4 curves per type ("ordinary (3)", "(4)"). Over all Weierstrass models at q = 9 and 27, the bijective-centre curves are exactly the j = 0 curves with −a₄ a non-square, each with exactly one centre.
   - Caveat: a smooth plane cubic without a rational flex is not a Weierstrass model. That can only happen for ordinary curves with rational 3-torsion, so "none for ordinary curves" is exhaustive only over Weierstrass models. The general statement is the cited monodromy argument.
7. **Refutation of W52's "no smooth cubic has a bijective centre in char 3 at q = 27, 81": CONFIRMED.** It was a sampling artefact.
8. **Lemma T3: CONFIRMED.**
   - The trace computation was re-derived step by step:
     - Im(u^σ − u) = ker Tr, since the kernel is F₃ and the sizes match;
     - the tangent condition is Tr((ν^{−1} − 1)u^σ) ≠ 0;
     - 2q/3 values of s give q/3 slopes, since the fibres of s ↦ s^{σ−1} have size 2.
   - Numerics agree. W52 only had the means 2.78, 8.70, … (that is, k ≈ q/3), so the exact value and its proof are new.
9. **Theorem C3E (i)–(iii): CONFIRMED.** (i) checked at q = 9, 27, 81; (ii) at q = 81; (iii) follows from E′.
10. **Odd characteristic p ≥ 5, C ≥ p + 6: CONFIRMED** (given W52 Lemma SA0, which I re-checked at q = 25 and 49).
11. **"Consequence for NO proofs … must use primality, or char > C − 6" (verdict 5, §6, ROUTE line, TRIED_LOG "Why it stopped", and the lead summary "as before"): INCORRECT as stated.**
    - The memo's own counterexamples violate "char > C − 6":
      - char 3 with C = 7 or 8 (3 > C − 6);
      - W52's q = 5^odd with C = p + 4 or p + 5 (p > C − 6).
    - So a proof that assumes p > C − 6 is *not* safe.
    - The correct condition is unchanged from W52: **primality / no proper subfield / p > C − 4**.
    - Char 3 now fits this pattern exactly: it fails at C ≥ 7 = p + 4. The general-p failure, C ≥ p + 6, is implied by it.
    - "As before" is wrong as worded: W52 said p > C − 4, not C − 6.
12. **Data tables** (`propo_char3_r4.txt`, `prime_test.txt`, `cap6_try.txt`): spot-checked; they are consistent with the summary.
    - The q = 27 S' values for the bijective centre (essE 12, ex1 9) reproduce exactly in my code.
    - The figures 0.03p–0.48p, (19, 6, 31) → 8 at cap 8, and cap 6 only at q = 27 all match the files.
13. **Repeat check.**
    - Not a repeat: this executes the W52 untried variants ("Prop O without bijective centres in char 3", "smooth-cubic reduction for p ≡ 1 mod 3", "smooth Ess in char 3 with C ≤ 8").
    - Partial overlaps, which the memo mostly acknowledges:
      - Lemma U is W52 Prop F step 1;
      - k ≈ q/3 is W52 `char3.py`;
      - the S_A families are W33;
      - x³ − ax is Dickson's.
    - Cross-wave note (not an error): sibling W54-charc-corridor reports finite data with ≈ 0.70q essential Fermat-cubic points at C = 9 at the primes 167 and 173. Ess is asymptotic, so nothing contradicts. But "nothing here touches primes" should not be read as evidence that primes are safe.
14. **Hygiene.**
    - Nothing was committed. Scripts write only to stdout and `../out/`. The repo is read-only except `prime_test.py`, which reads the W52 inventory.
    - `gfq.py` differs from W52's in its docstring header only, which contradicts "copied unchanged" (nit).
    - Outputs: 92 KB on disk, 67 KB of content (fine).

## REQUIRED edits

1. **(Correctness) Replace "must use primality, or char > C − 6"** with "must use primality / no proper subfield / p > C − 4 (as in W52). Char 3 fails exactly from C = p + 4 = 7. The general-p bound C ≥ p + 6 is weaker and implied." Apply this in:
   - memo verdict 5;
   - §6 first bullet ("q not prime with p ≤ C − 6");
   - the ROUTE TO PROOF line;
   - TRIED_LOG draft "Why it stopped";
   - the lead summary.
2. **(Labels) Census wording.** In verdict 2, §2 and the TRIED_LOG draft, either say "0 among the 2–4 sampled ordinary / −a₄-square curves per q", or cite this review's exhaustive check (all smooth Weierstrass models at q = 9, 27: bijective ⇔ a₂ = 0 and −a₄ a non-square, exactly 1 centre each). Add the Weierstrass-model caveat for ordinary curves with rational 3-torsion.
3. **(Barrier rows)**
   - In row "Smooth essential-cubic lemma Ess …", replace "Char 3 is open (Prop O has no bijective centre on smooth cubics there; …)" with: "Char 3: smooth Ess FAILS for C ≥ 7 at every q = 3^r, r ≥ 2 (W54: y² = x³ − νx, ν a non-square, has the bijective centre (0:1:0); the two-graph has exactly q/3 tangents per point). It is open only for C ∈ {4, 5, 6}. Every q = p^r (r ≥ 2) fails for C ≥ p + 6 (Prop O_gen). The proof condition 'primality / no proper subfield / p > C − 4' is unchanged."
   - In row "Reduction of Ess to NO …", add: "W54 Prop O_gen (conic repair, +5) and Cor BB′ extend Prop O / Cor BB to all q (constant 2δ). U1 is reduced only in the small-set regime."
4. **(Citation)** Cite Blokhuis–Brouwer 1986 directly, and identify arXiv 1508.06020 as Bishnoi–Clark–Potukuchi–Schmitt.
5. **(Nit)** `gfq.py` header: "unchanged except for this docstring line".

Optional:
- In Cor BB′, note that at q = 3^r the bijective centre gives the W52-strength bound (2 − δ)q + 2 at C + 3.
- In (b), the load bound on lines through O is C + 2, not C + 3.

## Verdict

GO as a barrier refinement, once required edits 1–3 are made: the char-3 question is settled with correct proofs, and W52's claim is correctly refuted. NO-GO as a route to proof.

SURVIVES AS ROUTE TO PROOF: no — Prop O_gen turns the known non-prime YES families into smooth-cubic Ess counterexamples (char 3 from C ≥ 7), and its only all-q reduction (Cor BB′) concerns sets smaller than 2q, so the "bounded loads ⇒ structure" gap at primes is untouched.
