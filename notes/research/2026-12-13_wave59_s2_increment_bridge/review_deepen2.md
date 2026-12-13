# Adversarial review of deepen2.md (W60-S2-bridge-weakest)

Date: 2026-12-13. Reviewer code: `review_scripts_deepen2/`. It has its own GF(3^r) and GF(p^3) arithmetic, built from a primitive-polynomial search, and imports nothing from `scripts_deepen2/`. Outputs: `e27.txt`, `e243.txt`, plus the console results quoted below.

## 0. AGY check, done first as the user asked

- **Sources.** I fetched the arXiv:2510.15332 abstract page and the v2 HTML again today.
  - Versions: v1 of 17 Oct 2025 and v2 of 30 Sep 2026. There is no v3.
  - Publication: DCC 94 (2026) no. 10, Paper 217, DOI 10.1007/s10623-026-01958-z.
- **The theorem statements in deepen2.md §1 are correct.**
  - Thm 1.2: q odd; fewer than c₀ log q conics never form a blocking set.
  - Thm 1.3: d ≥ 3 and char > d; then ℓ(q) → ∞.
  - Thm 1.4: c_d log q curves of degree d do block, for any q.
  - Thm 3.1: if every component has degree ≥ 2 and is reflexive, then the curve is not blocking for q large. The statement has no parity hypothesis; "q odd" is the standing assumption of §3.
- **Word search of v2.** Singer, torus, cyclic, subgroup, invariant, Fourier, Jacobi and "character" (excluding "characteristic") do not occur.
- **Separation from AGY: CONFIRMED.**
  - deepen2.md does not re-prove anything in AGY.
  - Its classes are one of the following:
    - arbitrary bounded-load sets;
    - window tori, whose order and index are both unbounded;
    - Prop. T, curves of unbounded degree 3^k in characteristic 3 ≤ degree, which is outside the hypothesis p > d of Thm 1.3.
  - AGY is cited (§1, §7).

## 1. Per-claim verdicts

| claim | verdict | notes |
|---|---|---|
| M1 (a)–(c) | **CORRECT (logic)** | Re-derived. This is trivial logic. Calling it "the reason all bridges collapsed" is a fair observation. |
| M2 | **CORRECT (logic)** | |
| M3 kill line | **CORRECT** | Re-derived. \|S″\| ≤ C(p+1) + δp ≤ (C+1)(p−1) for large p. Lines that miss S″ but meet S number ≤ (δp + 3C)(p+1). (ii)⇒(i) holds since \|S\| ≤ C(p+1). (iii)⇒(ii) holds by F1. *Nit:* the summary says "Z ≈ e^{−6} = 0.0025 at C = 5". The value actually used is Z_19(6) = 0.0013, about half that. |
| L1–L4 | **CORRECT as implications** | These are W1-A13 Thm 1 and W2-amplif, as the note says. |
| "weakest 99% bridge not known ≡ NO_C is Q_C^{(C+2)}" | **WRONG (overclaim)** | NO_C^{(g)} gets weaker as g decreases. W1-A13 Thm 1 ("e_C ≤ C+2 ⇒ c ≤ C+1") gives NO_{C+1} ⇒ NO_C^{(g)} for every 1 ≤ g ≤ C+2. No known result gives NO_C^{(1)} ⟺ NO_C: TRIED_LOG records the corollary "e_C ≥ 1 ⇔ e_C ≥ p^{1−o(1)}" as FALSE (a quantifier error). So the weakest rung not known to be equivalent is Q_C^{(1)}, the affine version with one skew line, not Q_C^{(C+2)}. The correct statement: the whole range 1 ≤ g ≤ C+2 lies between NO_{C+1} and NO_C, and Q_C^{(C+2)} is the strongest rung there. The finite fact "e_C is 0 or ≥ C+3 where known" proves nothing. |
| Barriers for Q_C^{(g)} (Theorem A, q = 3^r, q = 27) | **CORRECT** | The q = 27 and 3^r facts were re-verified (below). |
| S, sandwich | **CORRECT** | X_C(g/N) = NO_C^{(g)}, which makes Q vacuous. Q ∧ S1 kills D(C, ≈(Z−δ)p²). The falsity part is heuristic, and is labelled so. |
| F1 | **CORRECT, and stronger than stated** | Re-derived: Σ_ℓ L(ℓ)L(hℓ) = \|S\|² + q\|S ∩ h⁻¹S\|, hence Σ(L − P_H L)² = q\|S\|(1 − E_H). This holds for **any** group of collineations H acting on all lines. The torus "degenerate correction" is therefore unnecessary. Independent check in the Singer model, p = 7 and 11, all proper subgroups, 6 random sets: max error 1.1·10⁻¹⁶. |
| F2 | **CORRECT** | Independent minimum ratio 2.78 (bound 1). |
| F3 | **CORRECT** | R3 with m = 1 gives NO_{C−t} with t ≥ j0. For C = 4..9, C − j0 ≤ 3. The sub-orbit-arc remark ("density ≲ e/√p") has no proof. Minor. |
| G (a), (b) | **CORRECT (trivial logic)** | |
| G (c) | **IMPRECISE** | (1) S2 is proved only on the narrower window t ≥ 2j0, t^{2j0}e^{2j0−1} ≤ p^{1/2−ε}, but Q1% and S1% are defined over W (the j0 window). So "S1% is proved for η ≥ 1 − δ0/(4C)" holds only after restricting H to the S2 window. Either restate G(c) on that sub-window or define the split there. (2) The threshold must be strict with an ε: η > 1 − (δ0 − ε)/(4C). At equality, L1 and S2 do not contradict each other. (3) G(c) says "C ≤ 10" and G(d) says "C ≥ 10", so the ranges overlap. |
| G (d), (e) | **CORRECT / weak** | (e) is a statement about which reductions are known, not a theorem. |
| "the only split in the Fourier family that is not a reformulation" | **NOT A THEOREM** | The "Fourier family" is never defined, so uniqueness is not proved. Downgrade it to a heuristic or observation. Also, for η at or below the random level 1/\|H\| + \|S\|/N, S1% is essentially NO_C, so the 1% split is non-trivial only for η in a middle range. That range should be stated. |
| Prop. T (sets) | **CORRECT; sets already in the repo** | Proof re-derived: gcd(3^k − 1, 3^r − 1) = 2, F_3-linear kernels, and the histogram count 242·80 = 19360. Independent code, using exactly the non-square g: q = 9 (k = 1, 4/8), q = 27 (k = 1, 2, 13/26), q = 243 (k = 1, 2, 121/242). The histogram {1: 39206, 2: 243, 3: 484, 4: 19360} was reproduced, and q = 9 gives {1: 50, 2: 9, 3: 16, 4: 16}. **Provenance:** W25-nondesarguesian §3 already computed ℓ = x³, x⁹, x²⁷, x⁸¹ giving cap 4 in PG243, and W33 Thm A covers the subfield case. deepen2.md should cite W25 §3 for the general-k sets. Only the "window-shape" remark is new, and it is a one-line observation: H_{1,σ} = H_{3^{r−k},1}, width min(3^k, 3^{r−k}). |
| Prop. T consequence 1 (Strategy 1 needs char > t) | **CORRECT** | This is an analogue statement at q = 3^r, since S1% is stated for primes. It mildly sharpens synthesis §2 ("Lemma M1 needs p > t"). |
| Q27 / consequence 2 (Q1% false at q = 3^r via S_3) | **PROOF INCOMPLETE; numerically true** | The bound E_H(S_3) ≤ 2·gcd(t − 3s, \|H\|)/\|H\| + 1/q was re-derived for **diagonal** H, and it holds in every case computed (q = 27, 243). But W and Q1% range over **conjugates** of torus subgroups, and E_{AHA⁻¹}(S_3) = E_H(A⁻¹S_3) is not covered. A repair is available. S_3 lies on two cuspidal cubics, so Bezout gives \|S ∩ hS\| ≤ 36 + 2 unless h maps one cubic onto another. The set of such h is a union of ≤ 4 cosets of Stab(cubic), which has order q(q−1) (its maps are x ↦ ax + b, y ↦ a³y + b³). A cyclic 3′-subgroup of the stabiliser lies in a torus fixing the triangle {(b, b³, 1), (1:0:0), (0:1:0)}, and this returns the problem to the diagonal computation. This repair should be written out. Numerically, 10 random conjugates at q = 27 give E ∈ [0.096, 0.115], at the random level (about 0.11). 16 random conjugates at q = 243 give E ∈ [0.0117, 0.0188], again at the random level. |
| q = 27 energies 1/9 | **CORRECT** | Independent: E = 0.1111 for H_{1,2}, H_{2,3}, H_{1,4}, H_{3,4}, H_{1,5}, … (e = 1, 2). H_{1,3} gives 1, and so does the trivial \|H\| = 2 case (e = 13). |
| Step that fails at q = 27 | **CORRECT** | W(4, 27) = ∅, while S_3 and S_9 are (1..4)-sets. |
| Data table | **REPRODUCED, one improvement** | Independent annealer: q = 7, C = 3 gives 7 (equal to e_3(7)). q = 9, C = 3 gives 14 (and 15). **q = 13, C = 4 gives 8**, below the 9 reported. These are "fewest found" values, so this is not an error, but the table value is not the optimum. The W1-A13 Thm 2 lower bounds (≥ 19, 29, 155) match the "known" column. |
| novelty_log.md entry | **ACCURATE** | It should also add W25 §3 as prior repo source for the general-k sets (done in the reviewer entry). |

## 2. Required corrections

1. In §0, §3 and §9, replace "weakest … is Q_C^{(C+2)}" with: "every Q_C^{(g)} with 1 ≤ g ≤ C+2 lies between NO_{C+1} and NO_C; the weakest is Q_C^{(1)} (affine); none is known to be equivalent to NO_C."
2. Prove E_H(S_3) small for conjugate tori, using the Bezout plus stabiliser argument above, or restrict the claim to diagonal H.
3. Restate G(c) on the S2 sub-window with a strict ε-threshold, and fix the C ≤ 10 / C ≥ 10 overlap.
4. Relabel "the only non-reformulation split" as heuristic, and state the non-trivial η range (random level < η < 1 − δ0/(4C)).
5. Cite W25-nondesarguesian §3 for the S_σ sets with general k.
6. Nits: "Z ≈ e^{−6}" in the summary (the value used is 0.0013); for q = 13, C = 4 the table value 9 is not optimal (8 found).

## 3. Assessment

- **What remains true.** The logic (M1–M3, G(a)–(b)), F1–F3 and the Prop. T computations all hold. The ROUTE TO PROOF "no" verdict is correct and is, if anything, understated: M1 shows that a proved partner cannot yield anything weaker than NO_C.
- **What is open or new.** The one open object identified, S1% in the middle range, is genuinely open but has no attack yet.
- **What has no mechanism.** Q1% has none: its witnesses sit at random-level energies, and it fails (in analogue) at q = 3^r.

SURVIVES AS ROUTE TO PROOF: no — every bridge with the proved partner is a nonexistence statement (NO_C^{(g)}, and the weakest rung is g = 1, not C+2); the only non-reformulation split (1% energy, 4 ≤ C ≤ 9) needs an open middle-energy Strategy-1 theorem plus an inverse theorem Q1% with no mechanism, which fails at q = 3^r.
