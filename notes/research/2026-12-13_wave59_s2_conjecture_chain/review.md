# Review of W59-S2-conjecture (memo.md): structure conjecture S2-AI and the chain to NO

Reviewer pass, 13 December 2026. Budget: one core at nice 19, about 25 min wall-clock. My independent scripts are in
`review_scripts/`:
- `indep.py`: its own GF(p^r) arithmetic. Torus orbits come from applying each group element to each point, not from
  the memo's orbit formulas. Existence of invariant sets is decided by CP-SAT over all lines.
- `lemR.py`: Lemma R and the union identity on random sets.
- `lw.py`: Lemma W.

AGY (arXiv:2510.15332 v2) was downloaded again today. A new entry is in `novelty_log.md`.

## Per-claim verdicts

| claim | verdict | notes |
|---|---|---|
| Prop U (union into K) | **CONFIRMED** (re-derived) | Elementary. The memo correctly calls it a repeat in substance of W49 Thm 1 / the union barrier. |
| Lemma Z | **CONFIRMED given S1-torus Thm B** | Thm B with j = a+1 ≤ t and M_{a+1} = 0. The formula checks. |
| Cor. Z1 | **CONFIRMED** | Load bound C/θ; \|S∩A\| ≥ (δ−θ)\|S\|; sides hold ≤ C/θ points. Correct. |
| Cor. Z2 | **CONFIRMED, but sketch level** | Uses A_j ≤ A^j. The S1-torus review (edit 3) asked for this to be made explicit or labelled sketch level. Z2 inherits that label. The side-point estimate 3C(p−1) is correct and needs no condition on side-orbit size. |
| Prop M (triage) | **PARTLY WRONG: REQUIRED edit 1** | (ii) for V2/V3 in K_win is true only when the tolerance does not depend on C (more precisely, η ≫ t·C/(cap budget)). For η ≤ ξ(C)/(C(C+1)), the memo's own Lemma R + R2 *prove* the S1. So that version cannot be "as hard as NO" unless NO is already proved. See below. |
| Lemma R | **CONFIRMED** | (a)–(d) re-derived line by line. Independent test (`lemR.py`): 13 random (1..C)-sets, C = 7..11, at p = 13 (H_{1,4}), q = 9 (H_{1,4}), q = 27 (H_{1,5}, H_{1,4}^{(2)}). All four conclusions hold every time, and A is H-invariant with max load ≤ C. Field-free, as claimed. |
| Union identity (L2) | **CONFIRMED** | Exact to 6 decimals in all 13 runs. |
| Lemma R2 | **CONFIRMED given Thm B + j0 certificate** | Each step checks: side orbits ≥ (p−1)/(et) > C; ν(0) ≤ ξN/(p−1)² ≤ 2ξ; Thm B for i ≤ j ≤ t; compactness. ξ\*(4) = 0.375 re-derived by hand: the law on {0..4} with those factorial moments is unique, ν(3) ≥ 0 forces μ ≤ 1, and ν(0)(1) = 3/8. |
| Lemma W | **CONFIRMED** (even C proved; odd C computed) | The even-C sign argument is correct. It also needs no sign for odd C: any μ with E_Pois[Π(X−r)] ≠ 0 is excluded. Odd C = 5, 7 reproduced (μ\* = 2.180607, min w = −1.26302; μ\* = 2.759003, −3.50864). |
| Theorem CH | **CONFIRMED as logic, but novelty mis-stated and conjecture over-strong** | REQUIRED edits 1 and 2 below. |
| Char 3 / q = 3^r | **CONFIRMED for the tame (char > t) reading only** | REQUIRED edit 3. |
| CP-SAT data | **REPRODUCED** (uncertified) | Details below. |
| BARRIERS row citations | **WRONG NUMBERS** | REQUIRED edit 4. |
| AGY positioning | **CONFIRMED** | Details below. |

### Independent computations (CP-SAT, one worker, all INFEASIBLE uncertified)

- **q = 9:** H_{1,4}, H_{3,4}, H_{1,4}^{(2)} and H_{1,5} all carry invariant (1..4)-sets of 28 points. This matches the memo.
- **q = 27, width 4:** H_{1,4} and H_{3,4} at e = 1 **and e = 2** are INFEASIBLE. The memo's file covers width 4 at q = 27
  only through (2,7) ≅ (3,4), e = 1. The e = 2 result is new here.
- **q = 27, other widths:**
  - H_{1,5}: OPTIMAL with 54 points at e = 1 and e = 2.
  - H_{2,5}: 55 points. H_{1,8}: 55 points.
  - H_{1,3}: 54 points.
  - (2,7): INFEASIBLE.
  - The memo lists only (1,5) and (1,8); (2,5) also carries a set. The S1-torus review already recorded the 55-point
    sets.
- **p = 31, 37, C = 5:** (1,4,1), (3,4,1), (1,5,1), (2,5,1), (1,5,3) at p = 31 and (1,4,1), (1,5,1), (2,5,1), (1,4,2),
  (1,4,3) at p = 37 are all INFEASIBLE, as the memo says. (1,4,3) at p = 31, C = 5 came out UNKNOWN in 60 s. The
  memo does not claim it; its C = 4 instance is INFEASIBLE.

### AGY (arXiv:2510.15332 v2, DCC 94 (2026) 217)

The v2 HTML was downloaded again today.

- Thm 1.2, 1.3, 3.1 and 1.4 were read verbatim. They agree with the memo §1 and with the novelty_log entries.
- Text search, 0 hits each: "Singer", "torus", "cyclic", "subgroup", "invariant", "almost", "increment", "stabil".
- "orbit" (4 hits) only refers to Frobenius orbits of L ∩ C. "multiplicative" (1 hit) is "constant multiplicative
  factor".

**Bounded t and e.** The memo's claim holds: this case, near-invariance included, is AGY's class.
- Lemma R(d) puts S within 2(C+1)η|S| = o(p) points of a union of ≤ Ce whole curves y^s = c x^t. These curves are
  geometrically irreducible of degree t ≥ 2, and reflexive for p > t.
- The proof of Thm 3.1 gives a positive proportion of skew lines.

**Where the chain goes beyond AGY.** Only e → ∞ (Ce → ∞ curves). AGY Thm 1.4 shows that about c_d log q curves can
block, so this case is genuinely outside AGY. The degree is bounded (t ≤ C), so the "unbounded" part is the index
only. The memo says this correctly.

## The substantive problems

**1. The o(1) tolerance is not what separates S2-AI from the dead versions.**

Theorem CH only uses C(C+1)·η ≤ ξ(C), plus p ≥ p1(C, ε) for the Thm B error. So it holds verbatim for the weaker
conjecture

  **S2-AI\*(C):** every (1..C)-set at a large prime has η_H(S) ≤ η\*(C) := ξ(C)/(2C(C+1)) for some window H.

S2-AI\*(C) is implied by S2-AI(C), so it is a strictly better target.

S2-AI\*(C) is not union-reachable either. From a (1..C0)-set T, an invariant piece of cap k with
η(T ∪ A) ≤ η\*(C) needs k ≳ 1/η\*(C) ≈ 2C(C+1)/ξ(C) > C ≥ C0 + k. More simply: R + R2 prove "no (1..C)-set has
η ≤ η\*(C)". If this were union-reachable it would prove NO.

So the memo's dichotomy "fixed η: as hard as NO / η → 0: survives" (§3.3(ii), §4 V3, §5.5 L2) is wrong as stated.
The correct threshold is η ≍ ξ(C)/C², not η → 0. V3 is dead only for η independent of C (or η ≫ ξ(C)/C²).

**2. Theorem CH completes the S1-torus §8 sketch; it is not an independent result.**

S1-torus §8 ("Robustness", solid at sketch level) already states that the chain closes if every (1..C)-set is
δ(C)p-close to an invariant set of width ≥ j0 and index ≤ p^{1/(2j0−2)−ε}. CH is that statement made rigorous, by a
cleaner route: majority rounding plus a missed-line count, instead of moment perturbation, which needed 2j0 − 2 ≤ t.

S2-AI(\*) is essentially the S1-torus §8 conjecture with t ≤ C added:
- Lemma R(d) turns η-almost invariance into closeness.
- Closeness gives small η, up to a factor |S|/p.

So the novelty entry "Theorem CH: not found in the repo" must become "completion of the S1-torus §8 robustness
sketch". The majority rounding itself is folklore; what is new is the exact-cap property (b) and the missed-line
bound (c).

**3. "False at q = 3^r" depends on the reading.**

The claim holds when the prime-power reading of the window requires tameness, or char > t as in AGY Thm 1.3:
- For C = 4, j0 = 4, so t = 4 is the only width.
- In characteristic 3, both t = 4 representations ((1,4) and (3,4)) are wild. Confirmed.
- So the class is empty and S2-AI(4) says "no (1..4)-set", which is false.

The unrestricted reading (wild groups allowed) is not established:
- Lemma R2 is unknown for wild H_{1,4}.
- The data only exclude *exactly* invariant sets with e ≤ 2 in one torus frame.
- q ≤ 729 is far below the quantitative window: 4^4·e^3 ≤ q^{1/2−ε} needs q > 65536.

At q = 27 itself the class is already empty quantitatively (256 > √27), before wildness enters. So the argument does
fail visibly at q = 27, as it must:
- Lemma R holds there (verified).
- Lemma R2/Thm B are not available (q not prime, t^j/√q ≫ 1).
- The conjecture's class is empty, so the conjecture is the false step.

The sentence "the 54-point cap-4 sets are not symmetric under any width-4 torus group (no width-4 invariant (1..4)-set
exists …)" is a non sequitur. It was checked only in the standard frame, for e ≤ 2, and for exact invariance.

**4. BARRIERS row numbers are shifted by +9 relative to the data rows of `BARRIERS_INDEX.md`.**

| content the memo means | memo row | actual row |
|---|---|---|
| W33 S\* | 79 | 70 (row 79 is the tangent-free off-S point) |
| W30 dichotomy | 60 | 51 (row 60 is counting mod primes) |
| W31 ultra-approx | 65 | 56 (row 65 is evolutionary search) |
| W49 union–averaging | 147 | 138 |
| trivial-stabiliser witnesses | 158 | 149 |
| stabilisers = search groups (W25) | 32 | 23 |
| first-moment models c ≈ 1.05 ln p | 27 | 15 / 18 |
| Conjecture J | 50 | 41 |
| Theorem T (char-3 sensitivity) | 52 | 43 |

The same shift appears in sister W59 notes (e.g. "row 130 / W46" is row 121). The conclusions drawn from these rows
are right; the numbers are wrong.

## REQUIRED edits

1. **§3.3(ii), §4 (V2/V3 rows), §5.3, §5.5 (L2), summary:**
   - State S2-AI with the constant tolerance η\*(C) = ξ(C)/(2C(C+1)) (S2-AI\*), and note that the o(1) version implies
     it.
   - Restrict the "fixed η is as hard as NO" verdict to tolerances independent of C (η ≫ ξ(C)/C²).
   - Add that for η ≤ ξ(C)/(C(C+1)) the S1 is *proved* (R + R2), so M(ii) cannot apply there.
2. **§0 table row CH, §9 Novelty, TRIED_LOG draft:**
   - Theorem CH = rigorous completion of the S1-torus §8 robustness sketch (δp-closeness chain), with t ≤ C added and
     the 2j0 − 2 ≤ t requirement removed.
   - Lemma R: majority rounding is folklore; the exact-cap (b) and missed-line (c) bounds are "not found in the repo".
3. **§7(a), q3 row, novelty_log wording:**
   - "S2-AI fails at q = 3^r" holds for the tame / char > t reading.
   - Under the unrestricted reading it is not established (R2 unknown for wild groups; data only for exact invariance,
     e ≤ 2, q ≤ 729, below the quantitative window).
   - At q = 27 the class is empty already because 4^4 > √27.
   - Delete or qualify "the 54-point sets are not symmetric under any width-4 torus group".
   - Add H_{2,5} (55 points) to the q = 27 list, and the width-4 e = 2 INFEASIBLE result at q = 27 (this review).
4. **§1 Repo and §7(c):** correct the BARRIERS row numbers (table above), or cite by wave id.
5. **Labels:** Cor. Z2 "solid at sketch level", inheriting the A_j ≤ A^j issue from S1-torus Thm D.
6. **Nit, §5.3:** the order bound is |H| ≥ p^{1 − 1/(2j−2) + ε/(j−1)}, not + ε.
7. **Nit:** say explicitly that, by R + R2 (proved), S2-AI(C) and S2-AI\*(C) are *equivalent* to NO_C for p large, not
   merely implied by it. The conjecture's conclusion is provably unsatisfiable by (1..C)-sets, so any proof of it is a
   proof of NO_C by contradiction routed through a symmetry statement. §7(b) half-says this; make it a sentence.

## What survives

- Prop U, Lemma Z, Cor. Z1, Lemma R, union identity, Lemma R2, Lemma W (even C), Theorem CH (as a reduction): all
  correct.
- The AGY positioning is correct: beyond AGY only via e → ∞. AGY is cited.
- The q = 27 behaviour is as required.
- The conjecture is open with no mechanism. The finite-p evidence (bounded or trivial stabilisers, rows 23/149) points
  against it, and its tolerance should be the constant η\*(C).

SURVIVES AS ROUTE TO PROOF: no — the chain is correct (and works with a constant tolerance η\*(C)), but the conjecture is provably equivalent to NO_C for large p, it completes the S1-torus §8 sketch without adding a mechanism, and the witness data at finite p point against it.
