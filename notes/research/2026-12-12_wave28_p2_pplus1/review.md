# Review of W28-p2-pplus1 (nonlinear / mod-r invariants with r | p+1)

Date: 12 December 2026. Adversarial review of `memo.md`, `scripts/` and `witnesses/`. All checks below use new code written
for this review (own construction of PG(2,p) with lines from canonical dual coordinates, own F_{p²} arithmetic, own Ryser
permanent, own tabu search); none of the lead's scripts were imported. Compute: one core, nice 19, about 9 min in total
(Ryser at q = 5: 2 min 46 s; tabu search: 6 runs, 60–120 s each; the rest under 1 min).

## Per-claim verdicts

| Claim | Verdict | Notes |
|---|---|---|
| Formula F (unique real point P on u; ζ_t bijective onto μ_{p+1}; R(u)^{p−1} = ∏ ζ_t(L)^{y_L}) | CONFIRMED | Re-derived by hand: ⟨Q,u⟩ = ⟨Q,u1⟩(t − μ_Q), ⟨Q,u1⟩^{p−1} = 1, and Q on u1 gives the factor ⟨Q,u0⟩^{p−1} = 1. Injectivity: (t−λ)/(t−λ′) ∈ F_p^* forces λ = λ′ because t ∉ F_p. Independent check: 200/200 random (S, P, u0, u1, t) at p = 3, 5, 7, 11, 13, using F_p(√d) with d a non-residue. |
| Prop A (homomorphic invariants into any abelian group are functions of y on Λ, so they hold on R1) | CONFIRMED | Trivial (both sides are homomorphisms that agree on singletons). It is a one-line generalisation of W13-galois Th. 1 and W14-segre-glt T3, as the memo says. The memo should also say that P ∉ S becomes m_P = 0 for signed m. |
| Prop B.1 (AᵀA ≡ J − I mod r; kernel ⟨1⟩; image {Σy ≡ 0}) | CONFIRMED | Re-derived; this works for composite r too, because N ≡ 1 mod r. Partly in the repo already: rank_3 A = N − 1 for p ≡ 2 mod 3 is W3-supersat4 O3 (ranks 30/31 and 132/133), and the shift Σ mod (p+1) is W12-radon P3 / W13-galois. |
| Prop B.2 ("for r ≥ 3, T ↦ loads mod r is injective on subsets") | REFUTED as stated (trivial exception) | ∅ and the full plane both have load vector ≡ 0 mod r, since A·1 = (p+1)·1. That is exactly ker = ⟨1⟩. Exhaustive check: q = 2, r = 3 (all 2^7 sets) and q = 3, r = 4 (all 2^13 sets). The only collision is (∅, PG(2,q)). `check_modr.py` treats this case as "expected", but the memo text omits it. Correct form: injective on subsets other than {∅, full plane}. For r = 2 it is injective up to complement (confirmed: 4096 collisions at q = 3, all complementary pairs). |
| Prop B.3 (no-zero-load is closed under complement) | CONFIRMED | |p+1 − x| ≡ −x mod r. |
| Prop B.4 (characterisation of residue load vectors) | CONFIRMED | Re-derived: shift m by s − t and use A·1 ≡ 0. |
| B_r(p) false ⇒ c(p) ≥ r; B_r(p) true if r > c(p) | CONFIRMED | |
| Lemma M3′ (q ≡ 2 mod 3 ⇒ some load ≡ 0 mod 3, any plane) | CONFIRMED | Re-derived: Σx² = s(q+s) ≡ s(s−1) ∈ {0, 2} but N ≡ 1. Independent check: exhaustive at q = 2, and 3000 random sets each at q = 5, 11, 17, with 0 counterexamples. Folklore level; it lies close to W14-tangents-M3. |
| Fermat congruences mod prime r > C are tautological on cap-C solutions | CONFIRMED (first half) / UNVERIFIED (second half) | Σx^{r−1} ≡ N is an identity when 1 ≤ x ≤ C < r. The claim "κ_3..κ_C are not fixed by the standard equations, so nothing beyond the two moments follows" is an assertion with no proof or computation, so it should be labelled heuristic. Same phenomenon as W26-arith-momentLP (killed as a tautology). |
| Barrier (a): q = 3^k, k ≥ 2, has a prime r ≥ 5 dividing q+1, and cap-4 sets satisfy B_r | CONFIRMED, but not new in substance | The factor list for k = 2..12 was recomputed with sympy and matches. Independent checks at q = 9: the Baer subplane (13 points) has loads {1, 4}, with 0 loads ≡ 0 mod 5 (a second witness besides the unital). "3^k+1 is not a power of 2" needs no Mihăilescu: 3^k+1 ≡ 2 mod 4 for k even and ≡ 4 mod 8 for k odd. This is a direct specialisation of the existing field-agnostic barrier: W1-A06 T3, W3-supersat4 O1, and the W24-lowerbound-judgement row ("any field-agnostic argument is capped by c(PG(2,3^r)) = 4"). |
| Barrier (b): Alon permanent lemma, B_r false ⇒ per(A) ≡ 0 mod r (r prime) | CONFIRMED | Correct use of the lemma (sets S_i = {0,1}, forbidden value 0 per row, over F_r). It needs r prime; for composite r, apply it to a prime factor. Exact permanents recomputed with an independent Gray-code Ryser in __int128: per = 24 (q = 2), 3852 = 2²·3²·107 (q = 3), 4598378639550 = 2·3²·5²·17·173·3474539 (q = 5). The residues mod 2, 3, 5, 7, 11, 13 match `permmod.out` exactly. |
| Corollary per(A_{PG(2,p)}) ≡ 0 mod 3 for p ≡ 2 mod 3 | CONFIRMED (proof); checked at q = 2, 5 | Correct as a consequence of M3′ and the lemma. The converse fails: per(A_{PG(2,3)}) ≡ 0 mod 3, yet 209 subsets of PG(2,3) have no load ≡ 0 mod 3 (exhaustive). So per ≡ 0 mod r is necessary but not sufficient for "B_r false", and computing it can only kill, never support. The memo should state this. Literature not checked (as the memo says). |
| Barrier (c): CN handles one forbidden residue per line only | UNVERIFIED (heuristic) | The degree count is right, but "no comparable tool" is a judgement, not a theorem. Label it heuristic. |
| Witnesses B_4(7), B_4(11), B_5(19) | CONFIRMED | An independent checker reproduces the exact load sets: {1,2,3,5,6,7}, {3,5,6,7,9,10,11} and {3,4,6..9,11..14}, with 0 loads ≡ 0 mod r. Independently, my own tabu search found a second B_5(19) set (223 points) in 3.7·10³ moves, so B_5(19) is robust. |
| "No mod-5 argument can prove c(19) ≥ 5" | CONFIRMED | Follows from B_5(19). |
| SA failures at p ≥ 23 are not evidence | CONFIRMED (and sharpened) | My independent tabu search also failed: B_4(23) best 14 and 15 violated lines (60 s and 120 s); B_5(29) best 14 and 13; B_4(31) best 48. So B_4(23) and B_5(29) are open, and the lead's B_r evidence is a single prime (p = 19) for r ≥ 5. B_5(29) is not idle: cap-5 sets exist at 29, so "B_5(29) false" would prove c(29) = 5. This deserves one sentence in the memo, without overclaiming. |
| §0 "(T) holds for r = 3" | REFUTED (wording) | (T) requires r → ∞. What holds is "B_3(p) is false for p ≡ 2 mod 3". |
| §0 "refuted as a route for r ≥ 5 in three independent ways" | REFUTED (wording; overclaim) | (a) refutes only field-agnostic proofs of (T). (b) refutes only a uniform statement such as "B_5(p) false for all p ≡ 4 mod 5"; (T) asks only for infinitely many p with some r → ∞, so B_5(19) does not refute (T). (c) is an absence of tools, not a refutation. The conclusion "no route" stands, but as a judgement backed by three obstructions, not a refutation of (T). |
| Novelty "not found in the repo": Formula F, Prop A for μ_{p+1}, mod-3 permanent corollary, B_5(19) witness | CONFIRMED | grep finds no "permanent" in notes/ outside this folder, and no Rédei-in-F_{p²} formula. |
| Novelty "not found in the repo": Prop B | REFUTED in part | rank_3 A = N − 1 (p ≡ 2 mod 3) is in W3-supersat4 O3. The kernel/shift picture is in W12-radon / W13-galois (Σ mod (p+1)) and W26-coding-schur (Smith form). Only the explicit mod-r injectivity and complement statements are new, and they are one-liners. |
| Hygiene | CONFIRMED | No absolute paths and no tooling mentions in memo, scripts or witnesses. Script paths are relative. |

## REQUIRED edits

1. **§2 item 2 and TRIED_LOG draft (Prop B):** replace "T ↦ loads mod r is injective on subsets (r ≥ 3)" with "injective
   except that ∅ and the full plane share the zero load vector (ker = ⟨1⟩)". `check_modr.py` already handles this case.
2. **§0 verdict:** change "(T) holds for r = 3" to "B_3(p) is false for every p ≡ 2 mod 3 (Lemma M3′), giving only c ≥ 3".
   Change "refuted as a route for r ≥ 5 in three independent ways" to "blocked for r ≥ 5 by three obstructions". Say
   explicitly that B_5(19) refutes only the uniform version (B_5(p) false for all p ≡ 4 mod 5), not (T), which needs
   only infinitely many p.
3. **§2 novelty:** cite W3-supersat4 O3 (rank_3 A = N − 1 for p ≡ 2 mod 3) and W12-radon / W13-galois / W26-coding-schur
   (shift Σ mod (p+1), Smith form). Restrict "not found in the repo" to the explicit mod-r injectivity and complement
   statements.
4. **§4(a):** state that this is the specialisation to mod-r arguments of the existing field-agnostic barrier (W1-A06 T3,
   W3-supersat4 O1, W24-lowerbound-judgement row), not a new barrier. Replace the Mihăilescu citation with the elementary
   argument (3^k+1 ≡ 2 mod 4 for k even and ≡ 4 mod 8 for k odd). Optionally mention that the Baer subplane of PG(2,9) is a
   second witness.
5. **§3 Fermat congruences:** relabel the second half ("κ_j not fixed by the standard equations, so no contradiction") as
   heuristic, and cite W26-arith-momentLP (same tautology).
6. **§4(b) and (c):** say that the permanent lemma needs r prime. Add that per ≡ 0 mod r is not sufficient: at q = 3,
   per = 3852 ≡ 0 mod 3, yet 209 sets have no load ≡ 0 mod 3. So the untried variant "per(A_{PG(2,7)}) mod r" can only
   kill, never support. Label §4(c) heuristic.
7. **§5 / TRIED_LOG draft:** add that an independent tabu search also fails on B_4(23) (best 14) and B_5(29) (best 13).
   So the r ≥ 5 evidence is p = 19 only. B_5(29) remains open, and if it is false then c(29) = 5 (cap-5 sets are known
   at 29).
8. **TRIED_LOG draft "Outcome":** carry over edits 1–4, so that it reads "Prop B (partly known: W3-supersat4 O3,
   W12-radon)" and "barrier (a) = W24 field-agnostic barrier specialised to mod r".

Optional: give the exact permanents (24, 3852, 4598378639550) in §4(b) next to the residues.

SURVIVES AS ROUTE TO PROOF: no
