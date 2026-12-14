# Review of W60-monodromy-check (memo.md)

Reviewer: adversarial review, 13 December 2026. Compute: under 3 minutes on one core at nice 19. My own code is in
`review_scripts/`: `gf.py` (a GF(p^r) implementation written from scratch, sharing nothing with `cheb.c`),
`load27.py`, `branch.py`, `weyl.py`, `ps.py` and `lemN.py`. Nothing outside this directory was edited, and nothing
was committed.

## Summary verdict

The mathematics of M1, M2, W, N and Theorem B is **correct**. I re-derived every step by hand and found no gap in any
lemma or in the constant 5(j+4). The memo has three problems:
- The **sharpness claim** is incomplete and mislabelled.
- The **§5.3 argument** about representations of H_{1,3} misses two cases. Its conclusion still holds.
- It presents the **q = 27 mechanism** without crediting deepen.md §7, where it already appears.

It also omits the tame H_{1,5} (1..4)-sets at q = 27 from its account of "the step that fails at q = 27".

No claim is refuted. The required edits are about attribution, completeness and labels.

## Per-claim verdicts

| # | Claim | Verdict | Notes |
|---|---|---|---|
| 1 | §1 setting: orbits C_κ; every generic line is h_λℓ_0(γ) for a unique (λ,γ); intersection polynomial P_κ | **CONFIRMED** | I re-derived the free action, the surjectivity of g(α,β) = β^{t−s}α^{−t} (gcd(t−s,t) = 1), the fibre = orbit, and g(ℓ_0(γ)) = γ. |
| 2 | M1 §2.1 normal form σ^s = κγ, f = Z^t + Z^{t−s} | **CONFIRMED** | σ^s = κ^{sv−tu}γ^{t(u'−v')−su'} = κγ. |
| 3 | M1 §2.2: critical values, ramification, primitivity (Lüroth), Jordan | **CONFIRMED** | Steps re-derived:<br>• b \| t gives p ∤ b, so h' = cb(Z−Z₀)^{b−1};<br>• deg g = t/b ≥ 2, and p ∤ deg g, so g' is nonconstant;<br>• ord_{Z₀} f' ≥ 2b − 1 ≥ 3 forces Z₀ = 0, so b \| gcd(t, t−s).<br>p ≠ 2 follows from p ∤ st(t−s), because 2 \| st(t−s). |
| 4 | M1 §2.3 descent (M ∩ K = L_σ, Gal(N_κ/L) = S_t) | **CONFIRMED** | MK = N_κ(ρ) is Galois over L: it is the compositum of N_κ and the Kummer extension L(ρ). The memo should say this when §2.4 takes the inertia group in Gal(MK/L) (nit). |
| 5 | M1 §2.4: branch points {0, ∞, w*/κ}; transposition inertia | **CONFIRMED** | Independent check (`branch.py`, gcd(P, P') over F_q[a]): for every γ ∈ F_q^* and 4–6 values of κ, the set of γ where P_κ is inseparable is exactly {w*/κ}. Cases checked: (p,r,s,t) = (7,1,1,3), (7,1,2,5), (5,1,3,7), (5,1,1,7), (7,1,3,8), (3,2,1,5), (3,3,1,5), (3,2,1,2), (5,2,1,3), (11,1,2,9). Several of these have p < t with p ∤ st(t−s). When p \| st(t−s) the set is empty, for (3,3,1,7), (5,2,2,7), (3,3,3,4), (3,3,1,4), (5,1,1,5), (2,4,1,4), (3,2,1,3). |
| 6 | M1 §2.5 Newton polygons: (s)(t−s) over 0, t-cycle over ∞, lowest terms | **CONFIRMED** | Gap 1/t, slope difference 1/(s(t−s)), t(u'−v') = 1 + su', −tv' ≡ 1 mod (t−s), −su' ≡ 1 mod t; tame orbit-length argument. Nit on remark 3: "degree divides s·t!" should say that the inertia orders are prime to p. That is the property actually used. |
| 7 | M2: S_t^k; ramification index s(t−s) over 0; arithmetic group = geometric | **CONFIRMED** | The memo's own wording of the Goursat/fibre-product step is right: E = A ∩ B is Galois; the proper normal subgroups of S_t contain no transposition; the branch points w*/κ_i are distinct. The inertia over 0 is cyclic, and its order is the lcm of the orders of its projections, s(t−s) (gcd(s, t−s) = 1). |
| 8 | Lemma W (W1–W5), constants (j+4)D√q for q ≥ (2j+3)² | **CONFIRMED** | Re-derived:<br>• 2g < kD + 2;<br>• (jD+2)√q + (2j+2)D + 1 ≤ 3D√q;<br>• dim H¹_c = 2g − 2 + #S for a geometrically nontrivial tame Kummer sheaf on an affine U;<br>• 2(j+1)D ≤ 2D√q. |
| 9 | Lemma N (degenerate set, j ≤ 2t) | **CONFIRMED** | Re-derived:<br>• ord_P a differs by exactly 1 between the two edges;<br>• the transitive S_t^k action on the A-sets;<br>• the swap argument needs 1 ≤ s ≤ t−1;<br>• gcd(s,t) = 1 gives Σa_i ≡ 0;<br>• the product of the roots is (−1)^{t+1}γ^{u'}κ^{−v}, so F = (κ'/κ)^{va} is constant.<br>Independent sums (`lemN.py`, p = 61, 73; patterns (2,2), (2,1), (3,3); e = 2, 3, 4): {\|T\| > p/2} equals the predicted set in 4 of 5 configurations. The fifth, (73,(1,3),e=3), is a threshold artefact: #tuples < p/2 there, but the predicted m⃗ still have \|T\|/#tuples = 1.0000 exactly. Largest nondegenerate \|T\|/√p is 4.21, well inside the bound (j+4)D. |
| 10 | Theorem B constant 5(j+4); 3(j+4) for q ≥ 49 | **CONFIRMED** | Re-derived:<br>• Σ_c√(eβ_c) ≤ eμ (because β_c ≥ 1/e when β_c > 0);<br>• weight ≤ e^{j−1}μ^j;<br>• (2√q+1)/(q−1) ≤ 5/√q for q ≥ 4, and ≤ 3/√q already for q ≥ 6. So "3(j+4) for q ≥ 49" is conservative but true. |
| 11 | Remark 1: everything holds over F_q with char ∤ st(t−s) | **CONFIRMED** | Every use of p > t is one of: p ∤ t(t−s) (simple critical points); p ∤ s (distinct critical points; Z'^s ≠ −1); p ∤ deg g; tameness (inertia orders built from 2, s, t−s, t). |
| 12 | Remark 1 / §5.3: "the hypothesis p ∤ st(t−s) is **sharp**: if p divides t or t − s … M2 fails" | **OVERCLAIM / mislabelled; true after completion** | (a) It omits **p \| s**. There w* also vanishes (factor s^s), and M2 fails too. My data, (3,4) in characteristic 3 with κ = ±1 (`ps.py`): at q = 243 the Fix pairs (1,1), (2,2), (4,1) never occur, so the sign product is −1; at q = 81, (1,2) and (2,1) never occur, so it is +1.<br>(b) The memo labels the claim **solid** in §0 and **data** in §7. A two-line proof exists. For gcd(s,t) = 1, disc(Aa^t + Ba^s + C) is a monomial times [t^tA^sC^{t−s} − (−1)^t(t−s)^{t−s}s^sB^t]. If p divides one of s, t, t−s (they are pairwise coprime, so at most one), one term vanishes and disc = c·κ^{a}γ^{b}. If b is odd, every N_κ contains the same F̄(√γ), so M2 fails for k ≥ 2. If b is even, the geometric group lies in A_t, so M1 fails. |
| 13 | §5.3: every representation of H_{1,3} over F_{3^r} with 3 ∤ s't'(t'−s') has width > (q−1)/3, so Theorem B is vacuous there | **CONCLUSION TRUE, PROOF INCOMPLETE** | (a) The memo treats only unit multiples w(1,3). It omits the coordinate permutations (Weyl group S_3), which preserve the vertex triangle and the generic lines and give the forms (2,3) and (−1,2). `weyl.py` includes them and enumerates all representations for q = 27, 81, 243, 729, 2187: the minimum width of a 3-free representation is 11, 29, 83, 250, 731, all > (q−1)/3. A uniform proof: t' ≡ λs' with λ ∈ {3, 1/3, 3/2, 2/3, −2, −1/2}, and if both are ≤ n/3 the congruence becomes an equality, forcing 3 \| s't' or making it impossible.<br>(b) Theorem B is about **H^{(e)}-invariant** sets. The q = 3^r sets are invariant under every H_{1,3}^{(e)}, which has the extra representations t' ≡ 3s' mod n/e. Example at q = 27, e = 13: H^{(13)}_{1,3} = H^{(13)}_{1,5}, which is 3-free with width 5. The bound needed is width > n/(3e). The error is then ≥ (n/3e)^j e^{j−1}/√q = n^j/(3^j e√q) ≥ n^{j−1}/(3^j√q), which is vacuous for every j ≥ 2. The class results need j ≥ 2, so the conclusion stands, but the written argument does not cover this case. |
| 14 | "The step that fails at q = 27 is M1 §2.4 (t = 3 = char)" | **CONFIRMED for H_{1,3}, INCOMPLETE overall** | Independent loads (`load27.py`, κ = ±1, (1,3)): q = 27 gives {1: 18, 4: 8} and q = 243 gives {1: 162, 4: 80}. These match deepen.md §7 (×n: 468/208 and 39204/19360). q = 9 and 81 give loads {0, 2, 3, 6}. The primes 31 and 37 have load 0 (4 lines each).<br>The deepen.md §7 table also lists **H_{1,5}-invariant (1..4)-sets at q = 27**, and (1,5) is tame (3 ∤ 1·5·4). For those sets M1, M2, W and N hold under remark 1. What fails is only the quantitative threshold: q = 27 < (2j+3)² for j ≥ 2, and the error 5(j+4)5^j/√27 is enormous. The memo's account ("The obstruction is the minimal width t = 3 = p") should cover this second mode. |
| 15 | §6.2 q = 27 mechanism (shared F̄_3(√γ), Frobenius sign product χ₂(−1), loads {1,4}) | **CORRECT but a REPEAT** | Re-derived: s = 1, t = 3, u = 0, v = 1, u' = 2, v' = 1 give P = κa³ − γa − γ², with disc = κγ³ in characteristic 3, so sign = χ₂(κγ) and the product over κ = ±1 is χ₂(−1). deepen.md §7 ("H_{1,3} at q = 3^r") already states this mechanism: coinciding resolvents, index 2 in S_3 × S_3, opposite signs for r odd, loads {1,4}. Labelling it "solid (§6.2)" without citing deepen.md §7 is an attribution error. The new contribution is the exact sign-correlation and TV numerics. |
| 16 | Numerics (93 prime runs; char 3/5 tables; 2088 character sums) | **CONSISTENT** (spot-checked, not re-run) | I read `cheb_full.txt` and the Part 3/4 lines match the memo's table. My independent code reproduces the qualitative findings: the branch locus, the q = 27 loads, the p \| s collapse, and the Lemma N degenerate set. |
| 17 | AGY check | **CONFIRMED, with nits** | I re-fetched arXiv:2510.15332v2 (HTML). Thm 1.2: q odd, fewer than c₀ log q geometrically irreducible conics. Thm 1.3: degrees in {2..d}, p > d, ℓ(q) → ∞. Thm 1.4: ≥ c_d log q curves of degree d block, with no characteristic hypothesis. Thm 3.1: reflexive components of degree ≥ 2, q large relative to d̃, proved with Entin's Chebotarev theorem (Thm 3.2) applied to the class of full cycles in S_{d_1} × ⋯ × S_{d_m}. The O_d constants are not explicit. AGY treats neither y^s = κx^t nor torus orbits.<br>Nits: (i) call AGY's constants "not explicit", not "ineffective"; (ii) AGY Remark 3.3 relaxes p > d to p ∤ (d−1) for **nonsingular** curves. These curves are singular, so the char ∤ st(t−s) refinement is not covered by AGY. The memo should cite Remark 3.3 when it calls its condition a refinement of AGY's. The novelty assessment stands: for bounded k and t, M1/M2 are in substance AGY/Entin plus Cohen 1980. |
| 18 | Chain placement; ROUTE TO PROOF: no | **CONFIRMED** | This is a verification of the S1 bottom layer. S2 is untouched, and S2 ⇔ NO_C (W59b-S2-bridge-weakest). The memo states no inverse statement of its own, so the NO_C-equivalence check does not apply. |

## Repeats (TRIED_LOG / BARRIERS)

- The q = 3^r H_{1,3} mechanism repeats deepen.md §7 (W59-S1-torus deepening). The two-graph family and its char-3
  minimality are W33-type1n-primepowers and W49-proportion-AGY (Bruen–Fisher).
- M1/M2 were already confirmed line by line in `wave59_s1_torus_invariant/review_deepen.md` items 2–3. "Independently
  re-proved twice" is accurate only if it counts deepen.md together with review_deepen.md. This memo is a third pass.
- The char ∤ st(t−s) remark also appears in wave60_torus_note memo §4 (labelled sketch there) and is used by
  wave60_torus_narrow review.md. The two must use consistent labels.

## REQUIRED edits

1. **Sharpness (§0 remark 1, §5.3, §7).** Add p | s to the failure cases (w* = 0 through s^s; data: (3,4) in
   characteristic 3, see claim 12). Either insert the two-line discriminant proof from claim 12(b) and keep the label
   **solid**, or label the sharpness **data** everywhere. Right now §0 says solid and §7 says data.
2. **§5.3, Weyl images.** Extend the argument to the coordinate-permutation images of H_{1,3} (forms (2,3) and
   (−1,2)), using the λ ∈ {3, 1/3, 3/2, 2/3, −2, −1/2} argument from claim 13(a).
3. **§5.3, index-e subgroups.** Theorem B concerns H^{(e)}-invariant sets. State that H_{1,3}^{(e)} has 3-free
   representations of width about n/(3e) (example: q = 27, e = 13 gives (1,5)). Show the error is still
   ≥ n^{j−1}/(3^j√q), which is vacuous for j ≥ 2. Replace the bound "≥ q^{j−1/2}/3^j" accordingly.
4. **§0 / §8 "step that fails at q = 27".** Add the second failure mode: the tame H_{1,5} (1..4)-sets at q = 27
   (deepen.md §7 table) satisfy every lemma, and only the quantitative threshold of Theorem B fails. "The
   obstruction is t = 3 = p" is correct only for the H_{1,3} family that is stable in r.
5. **Attribution.** In §0 and §6.2, cite deepen.md §7 for the q = 3^r mechanism (common quadratic resolvent, opposite
   signs, loads {1,4}) and present it as a re-derivation with new exact numerics. Rephrase "independently re-proved
   twice" as "third independent pass (deepen.md, review_deepen.md, this memo)".
6. **AGY section.** Change "ineffective" to "not explicit". Cite AGY Remark 3.3 (p ∤ d−1 for nonsingular curves)
   when calling char ∤ st(t−s) a refinement of AGY's p > d. Record that the statements were re-checked against the
   arXiv v2 HTML (this review).
7. **TRIED_LOG draft.** Add "repeat: q = 3^r mechanism = deepen.md §7", the p | s failure, and the §5.3 completions.

Nits (optional): say MK/L is Galois before §2.4 takes inertia groups in it; in remark 3, replace "degree divides
s·t!" by "all inertia orders prime to p".

## Final line

SURVIVES AS ROUTE TO PROOF: no — the lemmas M1/M2/W/N and Theorem B (5(j+4)) are correct and survive as a verified S1 layer (with the edits above), but they only support the restricted torus-invariant class; the S2 bridge is untouched and equivalent to NO_C.
