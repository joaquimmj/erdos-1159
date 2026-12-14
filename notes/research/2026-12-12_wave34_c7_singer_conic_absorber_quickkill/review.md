# Adversarial review: W34-c7 Singer one-orbit set + conic absorber (quick kill)

Date: 13 December 2026. Reviewer budget: one core, nice 19, about 35 minutes (including one aborted run, caused by a
slow primitive-polynomial search in my own code, since fixed). All independent code is in the session scratchpad and
is not committed. Nothing outside this file was edited.

## 0. Verdict

**GO, after the required edits R1–R5.** The kill is sound. The central claim (the premise is empty on 701..2003) was
reproduced exactly with independent code. The φ data were spot-checked by brute force, and the Fourier constant was
checked exhaustively at small p. Errors found:
- the Prop. 3 threshold is slightly wrong (d > 5p + 2 should read d ≥ 5p + 7);
- the claim that "at least 5 lines" are needed is false: 4 lines already suffice;
- one attribution is wrong;
- there are hygiene issues.

None of these changes the conclusion.

## 1. Independent checks run

1. **Census, independent re-implementation.** I wrote my own C generator: it searches for a different primitive
   cubic (for example x³ = 806x² + 808x + 808 at p = 809) and takes D as the trace-zero hyperplane, not [x²] = 0.
   Different Singer difference sets are related by a multiplier, and multipliers preserve coset and Frobenius-orbit
   structure, so the (K, z) statistics must agree. The difference-set property was asserted for p < 60. Window
   logic is the same ([2.5p, 6p], f = 0 coset u = 0, f = 1 orbits of size 3). Result over 701..2003 (18 s):
   - orbits 24,004, of which 11,006 have d in [p, 1.5p];
   - for K ≤ 7 / 8 / 9: min z = 10 (809, 2653), 3 (811, 3007), 3 (811, 3007);
   - in the band: 30 (823, 903), 16 (823, 903), 6 (829, 1087).

   This is **identical** to `data/zsummary_701_2003.txt`. In addition, the only K ≤ 7 set with z ≤ 12 in the
   whole range is p = 809, d = 2653.
2. **φ by brute force.** For the reported best conic at p = 829 (class 13, s = [123, 422, 184, 389, 480, 237]),
   φ was recomputed by enumerating all p + 1 points of every line and evaluating the point conic adj(S). This does
   not use the discriminant convention. Result: 0.58142, exactly as reported. The 1087 lines are projectively
   distinct. The brute-force mean over random conics is consistent with (p+1)(p+2)/(2N) = 0.50121.
3. **c0, exhaustive.** max over k ≠ 0 of |U(k)|/p, over all nondegenerate ternary forms, including every
   degenerate position relative to the conjugate triangle:

   | p | conics | max c0 |
   |---|---|---|
   | 5 | 12,400 | 2.34 |
   | 7 | 100,548 | 2.70 |
   | 11 | 1,609,300 | 2.92 |
   | 13 | 4,453,488 | 3.02 |

   This is consistent with c0 ≤ 4 and with the memo's sampled 3.16 / 3.23 / 3.64.
4. **4-line moment (refutes a sentence of Lemma 2's discussion).** p = 13, exhaustive over all nondegenerate
   conics. Take the concurrent lines (1,0,0), (0,1,0), (1,1,0), (λ,1,0). The number of conics non-external to all
   four is 559,728 for every λ except λ = 4 and λ = 10, where it is 571,896. Those two values are the
   equianharmonic cross-ratios (λ² − λ + 1 ≡ 0 mod 13).
5. **Re-derivations by hand.**
   - Lemma 1: gcd(p² − 1, p² + p + 1) = gcd(p² − 1, p + 2), which divides 3. Correct.
   - U(0) = p(p+1)/2 − p(p−1)/2 = p. Correct.
   - Parseval: Σ_{k≠0} |U(k)|² = N(N − p − 1) − p². Correct.
   - Coset formula. Correct.
   - Binomial numbers: z = 5.29 gives about 6·10⁻⁸; 1087·log₁₀(0.5012) = −326.1; 829⁵ ≈ 10^14.59. Correct.
   - Baer discriminant argument. Correct.
   - 27² + 27 + 1 = 757 is prime. Correct.
6. **Repo cross-check.**
   - BARRIERS_INDEX and TRIED_LOG have no conic-absorber or orbit-plus-curve-patch entry, so this is not a repeat.
   - Nearest relatives:
     - W1-B01 untried variant: "structured skeleton … predicted to fail unless the skeleton is near-blocking". This
       lead realises it, and the census shows the skeleton is not near-blocking.
     - W13-kestenband: robustness to patching.
     - W22A-curvefam: curve unions.
     - W25b: the same census, extended here to record z.
     - W28 / W29: Conjecture J.

     The memo should cite W1-B01 and W22A (R5).

## 2. Per-claim verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | Census: no K ≤ 7 set with z ≤ 9; best z = 10 at (809, 2653); band minima 30 / 16 / 6; near-instance 811, z = 3 | **CONFIRMED** (independent code, different Singer polynomial and hyperplane, identical output) |
| 2 | φ_max ≈ 0.55–0.60, equal to random-line controls, does not move towards 1 with more search | **CONFIRMED as DATA.** Best value reproduced by brute force; binomial-tail arithmetic checked. "P(φ = 1) ≈ 2^{−n}" is a heuristic, correctly labelled. |
| 3 | Exact mean (p+1)(p+2)/(2(p²+p+1)) | **CONFIRMED.** Holds for uniform conics, by transitivity. |
| 4 | Structured family: 1.57 M conics, max 0.597, explained by Frobenius triples | **PLAUSIBLE (DATA).** Not rerun. The explanation is consistent: sd ≈ √3 times larger on classes made of triples. The sentence "the variance observed in 3.3 equals the binomial value", used in §4 to support Lemma 2, concerns a non-uniform family to which Lemma 2 does not apply (R4). |
| 5 | Lemma 1 (Singer stabiliser of a conic has order ≤ 3) | **CONFIRMED (solid).** |
| 6 | Lemma 2 (moments 1–2 depend on n; moment 3 on n and the number of concurrent triples) | **CONFIRMED (solid).** |
| 6b | "A proof of φ < 1 must use the joint statistics of at least 5 lines" | **REFUTED.** The 4th moment depends on the number of concurrent quadruples with equianharmonic cross-ratio (exhaustive p = 13: 571,896 vs 559,728). Should read "at least 4" (R2). |
| 7 | Prop. 3: no φ = 1 once d > 5p + 2 (Deligne, c0 ≤ 4) | **CORRECT IN SUBSTANCE, WRONG CONSTANT (R1).** The proof gives d > (1 + c0)p + 1 + p/m with m = N/d. At d ≈ 5p, p/m = pd/N ≈ 5, not ≤ 1. The correct sufficient condition is d > ((1 + c0)p + 1)·N/(N − p), i.e. **d ≥ 5p + 7** for c0 = 4 (valid for all p, since (5p² + p)/(p² + 1) < 5.01). Label CONDITIONAL is right. c0 = 4 in general position follows from Deligne plus a tame SNC argument (Euler characteristic 4, j_! = j_*, affine complement); degenerate positions are not covered. Exhaustive small-p data (max 3.02 at p ≤ 13) support c0 ≤ 4 there too. |
| 8 | "Any max-coefficient argument stops at d ≈ 2p" | **OK WITH QUALIFIER (R3).** True for bounds uniform in k ≠ 0 (the only kind Deligne gives). Parseval fixes the rms over the whole spectrum, not over the subgroup frequencies {rd}. Rephrase as "any bound uniform in k ≠ 0". |
| 9 | Regime d ≈ 1.2p needs Conjecture-J-type cancellation; no theorem in the literature read | **CONFIRMED, with attribution fix (R3).** Conjecture J_j / Prop. S originate in W28-p5-torusK. W29-conjJ-lit is the (negative) literature check. |
| 10 | Char-3 control: q = 9, 81 Baer gives φ = 1; q = 27 gives 10/13 | **CONFIRMED (solid).** The discriminant argument holds for every odd square q, not only char 3. The memo cites rather than recomputes "Baer line set = one Singer orbit of order q + √q + 1". That is classical, and the embedding F_{q^{3/2}}*/F_{√q}* ⊂ F_{q³}*/F_q* makes it immediate. |
| 11 | "A proof must use primality" | **OVERSTATED (R3).** The q = 81 example forces only the use of **non-squareness** of q, because H of order q + √q + 1 exists only for square q. The memo's "(or at least not a square)" is the correct form and should be the headline wording. The example concerns only the conic step, not a blocking set. |
| 12 | Novelty: Prop. 3, Lemma 1 as applied, q = 81 in this role not found; "routine" | **ACCEPTABLE.** The wording is suitably modest. |
| 13 | ROUTE TO PROOF: no | **AGREED.** |

## 3. REQUIRED edits

- **R1 (Prop. 3 constant).** Replace "d > 5p + 2" by "d ≥ 5p + 7" (exactly: d > ((1+c0)p+1)·N/(N−p)) in §1, §4
  (statement and proof line), §6 barrier row, §7 TRIED_LOG draft and the lead summary. Remove the implicit
  assumption p/m ≤ 1.
- **R2 (Lemma 2 consequence).** Replace "at least 5 lines" by "at least 4 lines". Add: the 4th moment already
  depends on concurrent quadruples with equianharmonic cross-ratio, verified exhaustively at p = 13 (571,896 vs
  559,728 conics). Lemma 2 itself (moments 1–3) stands.
- **R3 (attribution and wording).**
  - Conjecture J is from W28-p5-torusK (Conj. J_j / Prop. S); cite W29-conjJ-lit as its literature check.
  - "max-coefficient argument stops at 2p" should read "any bound uniform in k ≠ 0 stops at 2p".
  - The headline "must use primality" should read "must use that q is not a square (the Baer obstruction); in
    particular primality suffices to exclude this example".
- **R4 (Lemma 2 vs. §3.3).** The structured family is not uniform over conics. State that its binomial-looking
  variance is DATA, not an instance of Lemma 2.
- **R5 (hygiene and log draft).**
  - (a) `census.py` writes f = 1 records with |T| = 1. These are Frobenius-fixed cosets, i.e. duplicates of the
    f = 0 record (for example both 809 lines in `census_701_2003.jsonl`). Note this in the memo or filter them.
    `zsummary.py` is unaffected (it requires |T| = 3).
  - (b) The TRIED_LOG draft says "no review.md". Change it to reference this review. Add to the outcome: "census
    reproduced independently (different Singer polynomial and trace hyperplane, identical output); c0 exhaustive
    over all conics ≤ 3.02 at p ≤ 13".
  - (c) Cite W1-B01's untried "structured skeleton" variant and W22A-curvefam as the nearest earlier ideas.

Recommended (not required):
- Add the exhaustive c0 table (p = 5, 7, 11, 13) to §4.
- Note that Prop. 3 (d ≥ 5p + 7) covers none of the instances this lead actually needed: real near-instances have
  d ≈ 3.3–3.7p and the idealised ones d ≈ 1.2p. Its only reach inside the window is f = 0 cosets with
  d ∈ [5p + 7, 6p].

## 4. Does the chain compose?

YES-side chain: one-orbit set with cap K and z missed classes, plus B ⊂ Γ, gives cap K + 2 iff every missed line
is non-external to Γ.
- Logically correct, and φ = 1 is necessary when B ⊂ Γ.
- Step 1 fails on data (exact census). Step 2 fails heuristically (equidistribution data plus the binomial model).
- The two kills are independent, so the direction is dead even if one of them is doubted.

The NO-side fragment (Prop. 3) composes correctly after R1. It is limited to d > 5p and adds no exclusion where the
Singer family actually lives (d ≲ 2p). It does not use primality and gives nothing towards Erdős 1159.

GO/NO-GO: **GO** (accept as a kill record after R1–R5).

SURVIVES AS ROUTE TO PROOF: no — the premise is empty on 701..2003 (independently reproduced), the conic step is
equidistributed like random lines (φ_max ≈ 0.58), and the only rigorous piece (Prop. 3, corrected to d ≥ 5p + 7)
excludes nothing in the regime d ≲ 2p where the family lives, which remains Conjecture J (W28).
