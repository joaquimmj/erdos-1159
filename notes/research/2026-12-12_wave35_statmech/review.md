# Review of W35-statmech (adversarial)

Reviewer compute: about 3 CPU-minutes, one core, nice 19. All independent code lives outside the repo, in a
separate working directory. None of the lead's scripts was imported. The independent pieces were:
- a Gray-code enumerator of all 2^N subsets of PG(2,q), q ≤ 5, with its own GF(4);
- a duality-based Bethe solver (golden section);
- a Newton-dual moment-Bethe solver;
- a witness checker for PG(2,p);
- a loop-weight script.

## Per-claim verdicts

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1a–c | The line-dependency graph is K_N; Shearer and Kotecký–Preiss reduce to Σ p_L < 1 | CONFIRMED (folklore) | Standard. |
| 1d | Lopsided LLL also reduces to the union bound, because same-type events are Harris-correlated | **WRONG (mechanism)**, conclusion survives up to ±1 in C | See R1 below. |
| 1e | C_UB table (9, 10, 14, 22, 32, 37, 49) | CONFIRMED numerically; **not new** | Recomputed exactly. C_UB/ln q → 2e ≈ 5.44, which is the Erdős–Silverman–Stein constant (PRIOR_ART.md). The parameter-blindness of LLL, lopsided LLL included, is W32 Prop 5 / BARRIERS row 29. |
| 2 | Exact n_s(q,C), q = 2..5 | CONFIRMED (independent) | My Gray-code enumeration reproduces every size profile, including 14,611,075 / 708,297,300 / 1,427,890,474, 640 = 360 + 280, 370,880 and 1,234,016. **Repeat:** W31-modcount (memo table, l. 24–25; data/counts.txt) already has these totals and the 360 Baer + 280 unital split. |
| 2b | Lee–Yang: no zero with Re λ > 0 except q = 5, C = 6, nearest 0.0368 ± 0.0867i | CONFIRMED | Recomputed from my counts. Labelling slip: q = 4, C = 5 (and q = 2, C = 3; q = 3, C = 4) is uncapped (C = q+1), yet zero-free. So "capped vs uncapped" is not the dividing line, and §3 lists 1.58 (q = 4, C = 5) under "C ≤ q". |
| 2c | n_13(PG(2,9), C = 4) = 7560 Baer subplanes | CONFIRMED | |PGL(3,9)|/|PGL(3,3)| = 42,456,960/5616 = 7560; Bruen's argument is correct. |
| 3a | Bethe values: p = 13, C = 4 gives +54.6@33; q = 81 gives −457.5; q = 243 gives −8771.4; p = 1229, C = 9 gives −5054.8 | CONFIRMED (independent) | Exact match. |
| 3b | q_B(C) = 22, 48, 97, 185, **340, 606** | **PARTLY WRONG** | Exact scan: 22, 48, 97, 185, **339, 603**. Above q = 200, `large.py first_neg` steps q by 7, so 340, 606 (and 1054 for C = 9 in out/large_thr.txt) are only grid upper bounds. Check: max S_B(339, 7) = −11.6 and max S_B(603, 8) < 0, while 338 and 602 are positive. |
| 3c | Two-sided refutation of uniform Bethe | CONFIRMED | The p = 1229 witness (wave25_structure/witnesses/p1229_K9_krmu_m4_r18.txt) was re-checked by my checker: 4915 points, loads in [1,9]. c(13) = 5 and c(3^r) = 4 are repo/paper facts. |
| 4a | Moment-Bethe values (−∞ at C = 3 for q ≥ 5; +11.3 at q = 11; −3.4 at 13; −38.3 at 16; −305.3 at 27; −5014.5 at 81; the prime table; +260.8 at 163) | CONFIRMED (independent Newton dual) | Exact match. Sign at C = 4 is monotone over 12..23. |
| 4b | "Violated at the primes 41, 43, **47** (C = 5)…, all with witnesses in the repo" | **WRONG for p = 47** | There is no cap-5 witness at p = 47 in the repo: c(47) ≤ 6 is the best bound (W4), and cap-5 searches at 47 failed (W15-growth-search, W22B; BARRIERS row "Group-invariant search for cap 5 at p = 47"). At C = 6, max S_B2(47) = +217.6, so there is no violation there either. The other witnesses were re-verified by my checker: 41 (99 pts, cap 5), 43 (101, cap 5), 191 (637, cap 7), 197 (787, cap 7), 461 (1713, cap 8), 797 (3187, cap 9), 1229 (4915, cap 9). q = 16 (39 points, cap 4) was re-checked in the W28-p1 review. |
| 4c | Moment-Bethe novelty | **Repeat** | This is the W15-growth-firstmoment KL-dual model in another normalisation: same C = 4 threshold p_C = 11, and its violations at 43 (C = 5) and 197 (C = 7) are already logged. The C = 3 case is the wave-24 moment row of BARRIERS. The memo half-admits this; the novelty list must drop it. |
| 5a | Prop 4: loop-series identity, ν_d = E(σ−x)^d/(x(1−x))^{d/2} | CONFIRMED | Re-derived through the orthonormal-basis expansion of b_a/Πb_i; single-edge terms vanish at the fixed point. |
| 5b | Prop 5: Inc(PG(2,ℓ)) ⊂ Inc(PG(2,q)) iff F_ℓ ⊆ F_q | CONFIRMED (classical) | Steps 1–3 are correct. Subplanes of PG(2,q) are PG(2,q0) with F_{q0} a subfield; this is classical, so do not list it as new. |
| 5c | ρ, 6-cycle layer, subplane-loop weights (e^{−37.8} … e^{−53.5}) | CONFIRMED numerically | Recomputed: ρ = −0.0065 (q = 81); Σ6 = −30, −462, −1.32·10⁴, −8.71·10⁵. |
| 5d | "The clean primality-visible terms are the subplane loops"; §6: char-restricted configurations "vanish identically for PG(2,p)", weights e^{−40}..e^{−55}; lead: "only prime-sensitive loop terms weigh at most e^{−38}" | **OVERREACH / partly false** | Counterexample: the Hesse loop Inc(AG(2,3)) has 9 points of degree 4 and 12 lines of degree 3 (21 vertices). It occurs in PG(2,3^r) (inside every PG(2,3) subplane) and is absent from PG(2,p) for every p ≡ 2 mod 3. Its total weight at the uniform fixed point is ≈ e^{−22.8}, e^{−22.5}, e^{−23.2} at q = 27, 81, 243 (count ≈ |PGL(3,q)|/216; order of magnitude). That is much larger than e^{−38}. Characteristic-restricted matroids realisable in char 0 (AG(2,3), non-Fano, …) do not vanish for all p. The e^{−38} bound covers one family only. |
| 5e | "Therefore … the separation is non-perturbative" (bold, §5; §0 item 4) | **HEURISTIC, mislabelled** | The series is not absolutely convergent: the memo itself shows the 6-cycle layer is super-extensive. Comparing the size of one family of terms with the gap e^{457} therefore proves nothing about what the sum "sees". The lead summary calls this an interpretation, but the memo body states it as a consequence. |
| 6 | Möbius line expansion; a_j formula; Z(0.7) at q = 2 | CONFIRMED | a_j for j > C was re-derived: (−1)^j[(−1)^C binom(j−1,C) − 1]. |
| 7 | ROUTE TO PROOF: no | CONFIRMED | Every correction above leaves the verdict unchanged, and none of them adds a proof route. |

### R1 (the lopsided-LLL error)
- For lopsidependency, the condition is P(A_L | ∩_{M∉Γ(L)} Ā_M) ≤ P(A_L).
- Take an "empty" event A_L, which is decreasing. Complements of other "empty" events are increasing. By Harris, A_L is negatively correlated with them. So the empty events need **no** edges among themselves, and the same holds for the overfull events among themselves.
- Only cross-type edges are forced. The lopsidependency graph is K_{N,N} (empty vs overfull), not K_N.
- Shearer on K_{N,N} reduces to the elementary Harris bound P ≥ (1−p_e)^N + (1−p_o)^N − 1, which is strictly better than the union bound.

| q | 13 | 211 | 461 | 1229 | 4099 | 10007 |
|---|---|---|---|---|---|---|
| C_UB (memo) | 10 | 27 | 32 | 37 | 44 | 49 |
| correct lopsided threshold | 9 | 26 | 31 | 36 | 43 | 48 |

At 7, 11, 27, 61 and 101 the two thresholds are equal. The Θ(log q) conclusion (→ 2e ln q) stands. However, "convergent expansion proves existence **iff** E#bad < 1", and "lopsided LLL reduces to the same thing", are false as stated.

## Literature
- arXiv/web search: no source connects Bethe or BP or loop series with blocking sets. Treat this as weak evidence: two searches only.
- The C_UB constant is Erdős–Silverman–Stein (c > 2e). AGY (arXiv:2510.15332) gives the better constant 2/ln 2 in Galois planes. The memo must cite both and must not present C ≈ 5 ln q as a barrier figure for YES constructions in general.

## REQUIRED edits
1. §0 item 1, §2 Prop 1(d), Consequence, §6, and the TRIED_LOG draft:
   - Replace the Harris argument with the correct one: same-type events are lopsided-independent, and the lopsidependency graph is K_{N,N}.
   - State the threshold (1−p_e)^N + (1−p_o)^N > 1 and give its table (one lower at 13, 211, 461, 1229, 4099, 10007).
   - Drop "iff" and "same thing" for lopsided LLL.
   - Cite Erdős–Silverman–Stein (2e) and W32 Prop 5 / BARRIERS row 29, and mark the YES side as a **repeat**.
2. q_B(C): change 340 → 339 and 606 → 603 everywhere (§4, §7, TRIED_LOG draft). Fix the q-step in `large.py first_neg`, or state it as a grid upper bound. Note that 1054 (C = 9, out/large_thr.txt) is a grid bound.
3. Remove **p = 47 (C = 5)** from every "violated at primes" list: §0 item 3, the §4 table, §6, the final ROUTE line ("41..1229" becomes "41, 43, 191, 197, 461, 797, 1229"), and the TRIED_LOG draft. Also update the lead summary. At C = 6 there is no violation (+217.6).
4. §5 and §0 item 4:
   - Relabel "the separation is non-perturbative" as **heuristic**.
   - Replace "the clean primality-visible terms are the subplane loops" with "one family of characteristic-visible terms".
   - Add the Hesse-loop counterexample (≈ e^{−22.5} at q = 81, absent for p ≡ 2 mod 3).
   - §6: char-restricted configurations realisable in char 0 do not vanish for PG(2,p). Restrict "weights e^{−40}..e^{−55}" to Inc(PG(2,ℓ)).
   - The lead's "≤ e^{−38}" must go.
5. §3 Lee–Yang: q = 4, C = 5 (and q = 2, 3 at C = q+1) are uncapped but zero-free. Rephrase "the capped models are zero-free; the uncapped one is not" as "all cases except q = 5, C = 6".
6. §7 Novelty:
   - Move "exact Z for q ≤ 5" to "already in the repo" (W31-modcount; only the Lee–Yang zeros are new).
   - Move moment-Bethe to "reformulation of W15-growth-firstmoment / wave-24 moment row".
   - Mark the C_UB table as ESS's constant at finite q.
   - Mark Prop 5 as classical.
   - What remains new: the two-sided plain-Bethe refutation with exact q_B, the Lee–Yang data, and the loop-series specialisation with its computed weights.
7. Hygiene: delete `scripts/__pycache__/` and the compiled binary `scripts/count` before any commit (or add a build line to the memo).

## GO / NO-GO
GO to log as a **dead end** in TRIED_LOG and BARRIERS once edits 1–7 are made. The YES side is largely a repeat (ESS, W32). The NO-side Bethe refutation is correct and confirmed by independent computation. NO-GO as a proof route.

SURVIVES AS ROUTE TO PROOF: no — expansions and (lopsided) local lemmas give only the Erdős–Silverman–Stein Θ(log q) bound (≈ 2e ln q), and every Bethe-type upper bound is beaten by verified prime witnesses (1229 for plain Bethe; 41, 43, 191, 197, 461, 797, 1229 for moment-Bethe, 47 removed); the loop series is not absolutely convergent, so its characteristic-visible terms (subplane e^{−38..−54}, Hesse ≈ e^{−22}) give no inequality.
