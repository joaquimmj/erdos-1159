# Adversarial review: W44-wigner-mub-tensor-magic

Reviewer scope: memo.md, scripts/, data/. Everything was re-derived by hand where possible and re-checked with
**independent code** (my own GF(p^r) built by brute-force search for an irreducible polynomial, my own phase-point
operators and symplectic form; nothing imported from `scripts/`). Review code: `review_scripts/indep.py`, `t1.py`
(dictionary), `t2.py` (Theorem S, Cor S_3, Theorem T, Baer/unital, parallel lines), `t3.py` (prime witnesses; run
from the repository root). Compute was about 3 CPU-min on 1 core at nice 19.

## Per-claim verdicts

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | I1–I3: A_u Hermitian unitary, Tr A_u A_v = q[u=v]; W = 1_S/s; affine-line operators P_L are rank-1 projectors, so the MUB marginals are loads/s | **CONFIRMED** | independent code at q = 5, 7, 9, 11, 27: errors ≤ 2e−14 |
| 2 | I4 Tr ρ² = q/s; I5 \|ρ_xy\| ≤ n_a/s (fibre Fourier coefficients) | **CONFIRMED** | same runs (I5 slack ≤ 6e−17). The frame-covariance step is standard for odd q |
| 3 | I6 Tr(A_uA_vA_wA_z) = q[u−v+w−z=0]·ω^{2[u−w,v−w]} | **CONFIRMED** | 60 random quadruples and 60 off-relation quadruples per q, at q = 5, 7, 9, 11, 27; max error 2e−14. The constant 2 is consistent with A_uA_v = ω^{2[u,v]}D_{2(u−v)}, since [u,v]+[w,z] = [u−w,v−w] when z = u−v+w. "Fitted" can be dropped |
| 4 | Theorem S: ρ_G² = (\|rad\|/\|G\|)P, so ‖ρ_G‖₁ = q/√(\|G\|\|rad\|) | **CONFIRMED** (proof re-derived; X² computation and rank are correct) | 18 random F_p-subspaces at q = 5, 9, 27, all matching exactly (trace norm and rank) |
| 5 | Novelty of Theorem S | **DOWNGRADE** | Write G^⊥ for the "gauge group" Σ_{ξ∈G^⊥} D_ξ. Its centre is rad G, and P is the stabiliser-code projector of rad. This is standard subsystem-code (Poulin 2005, Bacon) / stabiliser-formalism algebra, so it should be labelled "solid, folklore in substance" |
| 6 | Cor S_p (only {p, 1} at primes) | **CONFIRMED**, not new | This is the same fact as W30 Theorem F(i) and W35-pfr-km ("F_p² has only line subgroups"). It needs cross-referencing, not presenting as a new prime feature |
| 7 | Cor S_3: rad Γ_r = F_9 ∩ F_q | **CONFIRMED** | Re-derived via Tr(x x′³) = Tr(x^{1/3}x′). Independent: ‖ρ_Γ‖₁ = 1, 3, 3 at r = 2, 3, 4 |
| 8 | Theorem T (two-graph, r odd: ‖ρ‖₁ ≥ q/(2q·3^{−d}+1) → ∞) | **CONFIRMED**, with one gap in the write-up (R2) | The operator-norm argument is correct. Independent: q = 27 gives s = 53, ‖ρ‖₁ = 2.7883, bound 1.421, and projective loads 1..4 with the ideal point at the vertical direction. The memo's r = 7 run did not compute loads, and the cited W25 mechanism is labelled there "our reconstruction … not checked against Bruen–Fisher". The (1..4) property for all odd r needs an explicit proof in the memo |
| 9 | (A) field-agnostic refuted | **CONFIRMED** | Follows from 8 |
| 10 | "(A) at primes refuted by the data (C = 5, 7)" | **MISLABELLED (R1)** | A bound ‖ρ‖₁ ≤ T(C) is a constant, so finite data cannot refute it. Moreover, given Corollary W, the prime-only statement (A_p) is *equivalent* to NO_C: NO_C makes it vacuous, and (A_p) + Cor W gives NO_C. Correct label: "equivalent to NO (restatement); unsupported by data — witnesses up to p = 139 grow like √p" |
| 11 | Lemma H (Hölder) | **CONFIRMED** | (Σλ²)³ ≤ (Σ\|λ\|)²Σλ⁴, and the algebra to (q/s)√(s³/E) checks. Nit: the memo's "0.80–0.85 of truth" is really 0.74–0.84 in data/t2 (p = 19 gives 0.74, p = 13 gives 0.77) |
| 12 | Corollary W (‖ρ_S‖₁ → ∞ and no PSD ρ_S at primes, p ≥ p₀(C)) | **CONFIRMED modulo W30 Corollary F′**, which itself is "solid modulo recalled constants" (W30 deepen) | The guaranteed rate is only κ_C(p)^{1/2} ≥ (log p)^{c} (Green–Ruzsa) or exp(c(log p)^{1/b}) (Sanders), far below the observed √p. The memo should say so. "PSD ⇒ E ≥ s³/k²" is verified |
| 13 | (B) false for general S (parallel lines are PSD) | **CONFIRMED** | Σ over a parallel class is q·Σ P_L. Independent: min eigenvalue −1e−16 for 3 parallel lines at q = 9 |
| 14 | q = 9 Baer 3.000, unital 1.366; two-graph q = 27 2.788 | **REPRODUCED** exactly | independent code |
| 15 | Prime witnesses at the semicircle level | **REPRODUCED** (heuristic label correct) | Independent: p = 11, 13, 101, 139 give 2.072, 2.058, 4.759, 5.547, matching the memo to 3 decimals, with loads 1..4/5/7/7 re-checked. **Count error (R3):** there are 13 prime witnesses (p = 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 59, 101, 139), not 16; the table's 16 rows include Baer, unital and two-graph. "Within 1–3%": p = 19 is 3.1% below the RMT value (nit) |
| 16 | Load-only / monomial tests ≤ C(1+o(1)) | **CONFIRMED** (elementary) | Nit: s ≥ \|S\| − C ≥ q + √q + 1 − C, so "s ≥ q − O(√q)" can be sharpened to s ≥ q − O(1) |
| 17 | "Flat MUB marginals = the max-load condition" | **CONFIRMED**, tautological by I3 | — |
| 18 | ROUTE TO PROOF: no | **CONFIRMED** | See the final line. The reason should be restated per R1 |

## Repeat / overlap check
- No TRIED_LOG or BARRIERS_INDEX entry uses Wigner functions, phase-point operators, MUBs or magic, so the encoding is new to the repo.
- Overlaps that are not cited and should be:
  - I5 (entries = fibre Fourier coefficients) is the projection–slice identity of W38-joint-uncertainty and W12-radon.
  - Cor S_p repeats W30 Theorem F(i) and W35-pfr-km.
  - Corollary W is Barrier F-energy rewritten spectrally, which the memo says itself.
- §7's "BARRIERS row 107" is a *file line number*. Name the row instead ("Continuous / convex relaxations with Borsuk–Ulam test maps", wave 40).

## REQUIRED edits
- **R1 (label).** In §3, §8 and the TRIED_LOG draft, replace "(A) at primes … refuted (data)" with: "(A_p), the prime-only bounded trace norm, is equivalent to NO_C given Corollary W (vacuous if NO holds; implies NO via Cor W). So it is a restatement, not a target. The data (witnesses to p = 139, trace norm ≈ 0.849 q/√s rising like √p) show that any proof of (A_p) must go through non-existence." Reword "the two halves never meet in a contradiction" the same way. The field-agnostic (A) is false (Thm T), and the prime-only (A_p) is the conjecture itself.
- **R2 (Theorem T proof).** Add the elementary (1..4) proof for every odd r, with the ideal point P = vertical direction (0:1:0):
  - a line y = mx + b meets graph(±x³) in a coset of ker(x³ ∓ mx), which has size 3 iff ±m is a non-zero square, and size 1 otherwise;
  - −1 is a non-square for r odd, so for m ≠ 0 at most one kernel has size 3, and the line has load ≤ 4;
  - the map x ↦ x³ ∓ mx with trivial kernel is bijective, so every non-vertical line meets S;
  - vertical lines have load 2 + 1 = 3, and ℓ∞ has load 1.

  Do not rely on the W25 "reconstruction" or on the r = 7 run, which did not compute loads. State that ‖ρ_S‖₁ does not depend on where P lies.
- **R3 (count).** Change "16 prime witnesses / 16 witnesses, p = 11..139" to 13 prime witnesses (16 sets including the three char-3 sets), in the memo summary and the TRIED_LOG draft.
- **R4 (novelty).** Relabel Theorem S as "solid; folklore in substance (subsystem/gauge-group stabiliser algebra: centre = rad G)". Cross-reference Cor S_p to W30 Thm F(i) / W35-pfr-km, and I5 to W38-joint-uncertainty / W12-radon.
- **R5 (rate).** Under Corollary W, state that the proved growth is only √κ_C(p) (polylogarithmic or quasi-polylog), against the observed Θ(√p).
- **R6 (hygiene).** The directory is excluded by `.git/info/exclude` (pattern `notes/research/2026-12-13_wave44_*/`). Whoever files the memo must `git add -f` it, or record that it is intentionally local. Fix the "row 107" reference. Optional nits: Hölder ratio 0.74–0.84; s ≥ q − O(1); p = 19 is 3.1% off RMT; "fitted" constant 2 is derivable (claim 3).

## Overall
All mathematical claims survive: the dictionary I1–I6, Theorem S, Cor S_3, Theorem T, Lemma H, Corollary W and the
data. The only substantive error is a labelling one (R1): the prime-only half of (A) is not "refuted by data". It is
logically equivalent to the conjecture once Corollary W is in hand, which makes the "no route" verdict stronger,
not weaker. The lens turns NO_C into "bounded trace norm at primes", a restatement whose only prime-sensitive input
(trivial subgroup lattice) is already Barrier F-energy.

SURVIVES AS ROUTE TO PROOF: no — given Corollary W, the prime-only half (bounded trace norm at primes) is equivalent to NO itself, and the field-agnostic half is false (Theorem T, confirmed). The one prime-sensitive input (no non-trivial subgroups) is Barrier F-energy. All witnesses sit at the random semicircle level.
