# Review: wave 30, YES lens (constructions whose description grows with p)

Scope: I re-derived Theorem P (P1, P2, P3), the ternary dimension count and the fibred-set remark by hand. I wrote independent code from scratch (own GF(p^m) tables, lines as dual coordinates, poles computed from the Gram matrix of XZ − Y², ι_Q computed as the second intersection of Qx with the conic, not from the memo's E{a,b} formula). I re-ran the symbolic Hessian. I cross-checked against TRIED_LOG.md, BARRIERS_INDEX.md and the wave 23 records. About 3 CPU-minutes at nice 19. No other file was edited.

## Independent checks run

- Polar family, q = 7, 9, 11, 13 (k = 1..6, 3 random T each), q = 25 (k = 6), q = 27 (k = 3, 6): the blocking criterion P1 agreed with the direct line loads on every non-tangent line of every instance (0 mismatches). cap ≤ 2k held every time. Tangent lines were always met. k = 1 gave exactly q(q−1)/2 uncovered lines every time. Uncovered counts sit slightly below q²/2^k (q = 27, k = 6: 8, 9 against 11.4; k = 3: 75, 69 against 91), which is consistent with the O(k′q) term from parabolic ι.
- sympy: det Hess(Δ_g) = −32 (a+d)² (ad−bc)², confirmed. Also confirmed the identity Δ_g(ι) = tr(gι)² − 4 det(g) det(ι), which the memo does not state but which the proof needs (see R2).
- Hygiene: no absolute paths and no tooling mentions in memo.md, the data files or scripts/.

## Per-claim verdicts

| claim | label in memo | verdict |
|---|---|---|
| Q ↦ ι_Q is a bijection from the q² points off 𝒞 onto the q² involutions; every non-tangent line is Q^⊥ | classical | CONFIRMED (q(q+1)/2 split + q(q−1)/2 non-split = q²). |
| P1: cap(S_T) ≤ 2\|T\|; blocking ⟺ every ι has g ∈ T with g⁻¹ι non-elliptic; tangents always met | SOLID | CONFIRMED by hand and by independent code (q = 7..27, including 9, 25, 27). |
| P2: Δ_g nondegenerate ⟺ g not an involution | SOLID | CONFIRMED (sympy). |
| P2: Δ_{g⁻¹} ∝ Δ_g | SOLID | CONFIRMED. In fact Δ_{adj g} = Δ_g exactly. |
| P2: E(T) = q²/2^{k′} + O(k′q^{3/2}) | SOLID-std | CORRECT, BUT INCOMPLETE. The constant k′ is right (Σ_J 2\|J\| / 2^{k′} = k′). However the expansion silently needs that two Δ's are never proportional with a non-square factor. If they were, χ would flip sign and E(T) would be ≈ 0, which would give cap-4 blocking sets. This does not happen (proof in R2), but the memo neither states nor proves it. The cited 2-D character-sum bound needs a concrete reference or the bad-line argument (R4). |
| P3: \|S_T\| ≥ (q−1)k′ − 4k′², and cap ≥ k′(1 − O(k′/q)) ≥ (½ − o(1)) log₂ q | SOLID-std | CORRECT for T ∌ identity. The identity is not an involution, so the definition allows it, but it contributes a conic Δ_1 and no edges. Then the bound on \|S_T\| is off by one class (R3). The averaging over the q² non-tangent lines is right: external points lie on q−1 non-tangent lines and conic points on q. |
| First moment: k ≈ 2 log₂ q suffices, so cap ≤ 4 log₂ q + O(1) | HEURISTIC | Label correct. P2 cannot give this: the error term dominates once 2^k > √q. |
| Novelty "not found in the repo or the literature read" | — | NEEDS QUALIFYING. The mechanism (a union of t definable pieces, a product of quadratic characters, Weil, threshold ½ log₂ q − log₂ log₂ q) is the same template as W13-kestenband Thm 2 / Lemma W (PG(2,q²), Kestenband arcs) and the AGY Thm 3.1 spirit. The object, Schreier sets of PGL(2,q) on a conic, is new to the repo. "PGL(2,p) on a conic" appears as an untried variant in TRIED_LOG (W14-era group searches and W15-sq-witnesses), but as invariant sets, not Schreier sets. |
| Ternary dimension count in PG(2,3^m) (r ≥ m+1 ⇒ blocking) | SOLID | CONFIRMED. Wording point: random rank-(m+1) F_3-linear sets have caps 10–13 (memo's own table), not 4. The cap-4 sets of PG(2,3^r) are special linear sets (R9). |
| Ternary control data (q = 9, 27, 81 block; 11, 25, 29, 31, 83 do not) | DATA | Plausible and consistent with the dimension count. Not re-run. |
| Fibred/product sets: "cap ≥ min(\|A\|,\|B\|) ≥ √\|S\|" | SOLID | **WRONG AS STATED.** min(\|A\|,\|B\|) ≤ √\|S\|, not ≥. For {x ∈ A, y − λx ∈ B} the vertical lines x = a have load \|B\| and the lines y = λx + b have load \|A\|, so cap ≥ max(\|A\|,\|B\|) ≥ √\|S\|. The TRIED_LOG draft's "cap ≥ min fibre ≳ √\|S\|" has the same error (R1). The conclusion (cap ≳ √p) survives with max. |
| "This is the repo's Lemma P" (homology loads ≡ 0/1 mod d) | — | AMBIGUOUS CITATION. The repo has two Lemma P's: W15-sq-lemmaP-thmT (perspectivity groups) and results/counting/polynomial (the Blokhuis–Brouwer pencil bound). The statement as given is a variant of the W15 one. Naming the new result "Theorem P" adds a third P (R6). |
| Baer recursion yields nothing | HEURISTIC | Label fine. |
| Fixed-K table, polar flat at 2^{-K/2} | DATA | Consistent with table_fixedK.txt. For polar:3 at K = 6 the fill adds almost nothing, as expected: each point lies on about p/8 load-6 lines. "Curves cross near p ≈ 10³ for K = 8" is not yet true at 997 (polar:4 0.0621 against rand 0.0588) (R10). |
| "f_K grows like p^{0.4–0.6}" (summary and ROUTE line) | — | OVERCLAIM. f_K ≤ 1. The local slopes of rand:fill at K = 6 decrease (≈ 0.39, 0.40, 0.35, 0.33, 0.33), and a random capped greedy process is expected to saturate at a constant. Only "increasing on 113 ≤ p ≤ 997" is supported (R8). |
| Repo records "the repo has cap ≤ 7 at these primes" (113–211) | — | WRONG for 211. Cap-7 sets are known only up to p = 197; the best at 211 is 8 (wave 23). The record fit K ≈ 1.26 + 1.09 ln p uses records that are upper bounds, so "c(PG(2,p)) ≈ 1.1 ln p" should read "the repo's upper-bound records fit …" (R7). |
| ROUTE TO PROOF: no | — | AGREED. The universal phrasing "every construction whose description grows with p" must be cut back to the six families tested (R8). |

## REQUIRED edits (before commit)

- **R1.** §1 bullet "Products of multiplicative subgroups" and the TRIED_LOG draft: replace min by max: cap ≥ max(|A|,|B|) ≥ √|S|. For a single-pencil fibration, say cap ≥ max fibre ≥ |S|/(p+1).
- **R2.** P2: add and prove this lemma. For non-scalar g, h, Δ_h = λΔ_g with λ ∈ F_q^* holds iff h ∈ {g, g⁻¹} in PGL(2,q), and then λ is a square. Proof: Δ_g(ι) = tr(gι)² − 4 det g · det ι. Comparing gives ℓ_h² − λℓ_g² = 4(det h − λ det g)·det, where det is a rank-3 form and the left side has rank ≤ 2. So det h = λ det g and ℓ_h² = λℓ_g², hence λ = μ² and h₀ = ±μ g₀, which gives h ∝ g or h ∝ adj g. Then define k′ as the number of classes {g, g⁻¹} in T. This rules out the opposite-character case on which the expansion silently depends.
- **R3.** P3: exclude the identity from T, or treat it separately (replace k′ by k′ − 1 in the |S_T| bound).
- **R4.** Give a named reference for the 2-D multiplicative character-sum bound (statement plus source), or write out the fibring argument. In that argument, only O(1) lines through a generic F_q-point P₀ can make F|_L a constant times a square, because the Δ_g lie in no common pencil by R2. Without this, keep SOLID-std but say "standard, cited from [ref]".
- **R5.** Novelty wording: "new object (Schreier sets of PGL(2,q) on a conic); the counting is the W13-kestenband Lemma W / AGY Thm 3.1 Weil template (same ½ log₂ q − log₂ log₂ q threshold)". Add a cross-reference to the TRIED_LOG untried items "PGL(2,p) on a conic".
- **R6.** Rename "Theorem P", for example to Theorem PS (polar Schreier), and change it throughout memo and draft. Replace "This is the repo's Lemma P" with a precise pointer to W15-sq-lemmaP-thmT Lemma P, and state that the mod-d form is a variant.
- **R7.** §0: "the repo has cap ≤ 7 at these primes" becomes "cap 7 at 113, cap 8 at 211". In the question and in §4 item 4: "observed trend c(PG(2,p)) ≈ 1.1 ln p" becomes "the repo's upper-bound records fit K ≈ 1.26 + 1.09 ln p".
- **R8.** Summary, ROUTE line and TRIED_LOG draft: change "grows like p^0.4–0.6" to "increases over 113 ≤ p ≤ 997 (log-log slopes +0.36..+0.62; local slopes decreasing; f ≤ 1, so saturation is expected)". Change "every construction whose description grows with p" to "each of the six families tested".
- **R9.** §1 and §3: "the mechanism behind small caps in PG(2,3^m)" becomes "rank-(m+1) F_3-linear sets block every line (random ones have cap 10–13; the cap-4 sets of PG(2,3^r) are special ones)".
- **R10.** §4 item 2: "the curves cross near p ≈ 10³ for K = 8" becomes "projected to cross somewhat above 10³ (at 997: 0.0621 against 0.0588)".

## GO / NO-GO for commit

GO once R1–R10 are applied. R1, R2, R7 and R8 are the substantive ones. The others are wording and citations. No result changes sign. Theorem P(S) stays a correct family barrier (SOLID-std after R2–R4), and the data stay as reported.

SURVIVES AS ROUTE TO PROOF: no — Theorem P(S) is a correct, field-agnostic family barrier (cap ≥ (½ − o(1)) log₂ q for polar Schreier sets, independently confirmed at q = 7..27 including 9, 25, 27) and gives no YES family; it does not use primality, so it gives no NO argument; the other five families are erased by cap truncation over the range tested.
