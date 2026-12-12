# Adversarial review: W28-p5-torusK (Theorem K*, conic stabilisers, Singer gap)

Date: 12 December 2026. Scope: `memo.md`, `scripts/`, `results/` in this directory.
Method: every lemma re-derived by hand. Independent code was written from scratch and is not stored in the repo:
- an orbit-level exhaustive solver for H-invariant cap-C blocking sets. It enumerates all point orbits, including
  non-vertex side orbits, and all line orbits, and does not use the 1-D formulas;
- a direct line-count verifier;
- a K*2 and Fourier-magnitude checker;
- an F_{p³} discrete-log check of Identity 4.1;
- an LP margin scan;
- a brute-force subgroup enumeration of Z_n × Z_n.

CPU: about 6 minutes, one core, nice 19. No other repo file was edited and nothing was committed.

## Per-claim verdicts

| # | Claim (memo §) | Verdict | Notes |
|---|---|---|---|
| 1 | Lemma 1.1: every H ≤ T is H(e,f,r) = {(u, ζu^r)} (§1) | **REFUTED as stated** | A homomorphism from (F_p^*)^e to F_p^*/μ_f is not always a power map. It is one only when gcd(e, n/f) divides the exponent. Counterexample at p = 17: H = ⟨diag(g², g, 1), diag(1, g², 1)⟩ (order 64) is not H(e,f,r). Brute force finds 16/83 subgroups not of this form at n = 16, 51/345 at n = 36, 96/498 at n = 48 and 179/851 at n = 72. In all these cases every subgroup is H(e,f,r) **up to a coordinate permutation**, but no proof of that is given. No main theorem uses Lemma 1.1; only the §0 table row and §7 list it. |
| 2 | Lemma 1.2 (homology parts ≤ C via Lemma P; orders gcd(s,n), gcd(t,n), gcd(t−s,n)) | CONFIRMED | Re-derived. |
| 3 | Corollary 1.3 (torus:m, toruscyc:m need m ≤ C; order ≤ 6C²; no orbit-count barrier) | CONFIRMED | Uses diag(ζ,1,1) ∈ torus:m (definition in `compute/lsinv/groups.py`). |
| 4 | §2.1: H is a K_r group iff one of s, t, t−s is a unit mod n | CONFIRMED | |
| 5 | §2.1: "they exist only when the primes dividing s, t, t−s all divide p − 1" | **REFUTED (wording)** | The correct condition is that each of s, t, t−s shares at least one prime with p − 1. Example (2,15): 2, 13 and one of 3, 5 suffice. |
| 6 | §2.1 width D(H), minimising lift has gcd 1; witness widths 7, 13, 8, 9 | CONFIRMED | Logic re-derived; `results/width.out` is consistent with the text. |
| 7 | K*0 (sides) and K*1 (k ≤ C from \|S\| ≤ C(p+1), C < (p−1)/2) | CONFIRMED | H_{s,t} acts freely on torus points and on generic lines (a^s = a^t = 1 ⇒ a = 1). |
| 8 | K*2: invariants c = y^s x^{−t}, γ = β^{t−s}α^{−t}, load = N(cγ) | CONFIRMED | Re-derived (kernel and fibre sizes, invariance, trinomial invariant). Independent check on random generic lines × all orbits at (61,2,5), (101,2,5), (43,3,7), (71,2,7): 0 mismatches in 81,600 tests. (61,2,5), (43,3,7) and (71,2,7) are non-K_r cases not in the memo's list. |
| 9 | K*2 test count "13.9·10⁶" | **REFUTED (number)** | `results/kstar_check.out` sums to 9,932,448 ≈ 9.93·10⁶. |
| 10 | Indecomposability of Z^t + Z^{t−s} (gcd(s,t) = 1, p > t) | CONFIRMED | Re-derived step by step. The critical values s/t·Z^{t−s} are distinct and nonzero; the fibre of h over a critical value of g is a single point of multiplicity ≥ 3 and so must be 0; then b divides gcd(t, t−s). |
| 11 | K*3: primitive + transposition ⇒ S_t; base change σ = w^{1/s}; single finite branch point w*; Goursat ⇒ S_t^k | CONFIRMED (sketch level) | Re-derived: the formula for w* is correct; inertia at w* is a transposition because w = σ^s is étale at σ_i ≠ 0. In the Goursat step every proper normal subgroup of S_t (1, A_t, V_4 when t = 4) misses transpositions, so the common quotient would be ramified at w*/c_k. No gap found. |
| 12 | K*4 sieve and κ_t(p) | CONFIRMED (sketch level) | Genus: Riemann–Hurwitz with transposition inertia gives g ≤ kD_J/4 + 1, so the stated g ≤ kD_J/2 holds up to the +1, which the slack in κ_t (k+4 in place of k) absorbs. Σ_J D_J/Πj_c! = 2^{tk} is correct. The definition of κ_t dominates the error, using d_t ≥ 1/3. |
| 13 | Thresholds "κ_t ≥ 9 only from p ≈ 10^20, 10^25, 10^34, 10^44 (t = 2, 3, 5, 7)" | **Partly REFUTED** | Recomputed: 10^19.45, **10^24.25 (≈ 1.8·10^24)**, 10^33.9, 10^43.55. The t = 3 value matches the W25 review's corrected K_3 figure (1.7·10^24), not 10^25. |
| 14 | Theorem K* as a whole | CONFIRMED (sketch level); **known in substance** | K*0 and K*1 reduce S to V ∪ (≤ C bounded-degree curves). For bounded t this is AGY Thm 3.1, as the memo's own §7 says. The new parts are the explicit κ_t, uniformity in t = o(log p), and coverage of the non-K_r groups. The lead summary ("Theorem K now extends …") should say this too. |
| 15 | §2.3 Fourier form: \|N̂(χ)\| = √p when χ^s, χ^t, χ^{t−s} ≠ 1 | CONFIRMED | Independent numerics: \|N̂\|/√p = 1.000000 for every such χ at p = 61, 101, 43, 71. |
| 16 | Corollary K*e (index e, saturation): cap ≥ κ_t(p)/e when C < (p−1)/(et) | CONFIRMED | Re-derived: k′ ≤ Ce and K*4 needs no cap. The side condition must appear wherever K*e is quoted (see edits). |
| 17 | §3 split conic stabilisers via K_2 = Sym²(split torus) | CONFIRMED, with a missing condition | Sym² diag(z,1) = diag(z², z, 1), exponents {0,1,2}. The bound is cap ≥ min(m/2, κ_2(p)/e); the memo omits the m/2 side condition. "cs:m"/"cn:m" are not repo group names (the repo has csd:m/cnd:m) and are never defined; define them as the cyclic parts. |
| 18 | §3 non-split conic stabilisers: m ≤ 2C | CONFIRMED (given W15 Theorem T) | Sym²B/λ^{p+1} has eigenvalues μ, 1, μ^p with μ = λ^{1−p} of norm 1. U ∩ F_p^* = {±1}. |
| 19 | §3 mixed torus \|H\| ≤ C², and W26-alg-mixedtorus becomes a theorem | CONFIRMED only for \|H\| > C²; **summary overclaims** | W26 tested all d ≥ p/4 at K = 6, 7 with p = 41..101 (and K ≤ 10 at p = 61). Every case with p/4 ≤ d ≤ C² (e.g. d ≤ 49 at K = 7) is **not** covered by Theorem T and stays uncertified. The memo body says "for \|H\| > C²", which is correct. The lead summary ("turns the uncertified verdict into a theorem") is not. |
| 20 | (J2) C_2(h) = d exactly | CONFIRMED | Re-derived by double counting over lines. |
| 21 | Identity 4.1: C_3(h2,h3) = cyclotomic number (h2,h3)_m of F_{p³} | CONFIRMED | Re-derived (p − 1 representations per triple; Singer regular on lines). Independent check with my own F_{p³} arithmetic and discrete logs: 0 mismatches at (p,m) = (5,31), (11,7), (11,19), (11,133), (13,61), (23,7), (23,79), 27,880 patterns in total. Weil-range remark (m ≲ p^{3/4}) is correct. |
| 22 | Conjecture J_j | UNVERIFIED (open) | Plausible under the random-phase model, but no literature search was done (the memo says so). |
| 23 | Proposition S (conditional on J_j) | CONFIRMED as a conditional statement | Vandermonde expansion, main term m(kλ)^j/j!, and odd-J0 Bonferroni re-derived. J0 = 27 for C = 8 recomputed (and 23 for C = 7). |
| 24 | Moment LP: 4 moments suffice for C ≤ 7, 6 for C ≤ 11 (exact Poisson) | CONFIRMED numerically, fragile | Fine scan of the minimal relative moment violation over μ: C = 7, j = 4 margin 3.3·10⁻³; C = 8, j = 6: 6.1·10⁻³; C = 9: 2.3·10⁻³; C = 10: 7·10⁻⁴; **C = 11, j = 6: 3·10⁻⁵**; C = 12, j = 8: 4.5·10⁻⁴; C = 7, j = 3 and C = 8, j = 5 are feasible. The C = 11 entry is within floating-point noise of the LP solver and needs an exact rational certificate before it is quoted. |
| 25 | Singer J = 3, 4 correlation statistics (24 cases, p ≤ 373) | UNVERIFIED (not re-run) | Labelled [heuristic]; the labelling is adequate. |
| 26 | §5 classification of cyclic invariance groups | CONFIRMED for cyclic G, with caveats | p′-elements lift to semisimple elements; the characteristic polynomial splits as 1+1+1, 1+2 or 3. (e) "bounded order" is not a separate case: it overlaps (b)–(d). So "five cases" means four disjoint cases plus a remark. Case (c) omits the side condition C < (p−1)/(et). The non-cyclic part is a sketch (Jordan's theorem; abelian p′-subgroups of rank ≤ 3) and is UNVERIFIED. |
| 27 | §2.6 census H_{2,5}, H_{2,7}, H_{3,7}: cap-7 none, cap-8 only at 43, 71, 127, 151, 181 | CONFIRMED independently | My orbit-level solver is a different algorithm and includes side orbits. It reproduces every count at all 19 primes and both caps: 151: 16 T (k = 4); 181: 8; 71: 6 (k = 3) + 188 (k = 4); 127: 6 + 164; 43: 30 + 768 + 185; zero elsewhere; no cap 7 anywhere. |
| 28 | §2.6 "exhaustive in family" | **REFUTED at p = 43** | For H_{3,7} at p = 43 the x = 0 side orbit has size 42/gcd(7,42) = 6 ≤ C. The 1-D search assumes S ∩ sides ⊂ V and so misses sets containing that orbit. Independent count: 10,143 (T, side, vertex) cap-8 solutions containing (1:1:1), **7,624 of them with a 6-point side orbit** that the census cannot see. Cap 7 is still empty at p = 43 with side orbits included. p = 43 is also outside the K* hypothesis C < (p−1)/t. All other census primes have side orbits larger than 8. |
| 29 | Three fully verified cap-8 sets (151: 602 pts; 181: 722; 127: 380) | CONFIRMED | Independent check over all p² + p + 1 lines (matrix incidence): loads 1..8 with exactly the vertex masks listed in `results/hst_verify.out`. |
| 30 | Novelty wording ("not found in the repo") | CONFIRMED as worded | No H_{s,t} witnesses or saturation/K*e statements were found in other memos. W15 diag:k:a:b runs at 47 and 83 cannot contain non-K_r groups (n = 46, 82). |
| 31 | Hygiene | CONFIRMED clean | No absolute paths, and no tool or assistant mentions in the memo, scripts or results. |
| 32 | ROUTE TO PROOF: no | CONFIRMED | Only symmetric families are excluded. The Singer step needs an open phase-equidistribution statement, and even then it covers only order ≍ p. |

## REQUIRED edits

1. **Lemma 1.1**:
   - restate it as "up to a permutation of coordinates" and add a proof, or replace it with the Goursat form
     H = {(g^{ea}, g^{ja + (n/f)b})} with (n/e)j ≡ 0 mod n/f;
   - give the p = 17 counterexample to the current wording;
   - downgrade its label in the §0 table and in §7 until it is fixed.
2. §2.1: replace "the primes dividing s, t, t−s all divide p − 1" with "each of s, t, t−s has a prime factor dividing p − 1".
3. K*2 check: replace "13.9·10⁶" with "9.93·10⁶" in §2.2 and in the TRIED_LOG draft (and in any summary that repeats it).
4. §2.2 "Size": the t = 3 threshold is ≈ 1.8·10^24, not 10^25. For consistency, give t = 2 as ≈ 3·10^19.
5. §2.6 and the TRIED_LOG draft:
   - p = 43 (H_{3,7}) is not exhaustive for the 1-D search, because the side orbit on x = 0 has 6 ≤ C points;
   - add: "independent orbit-level recount including side orbits: still no cap 7 at 43; cap 8 has 7,624 additional solutions containing a 6-point side orbit";
   - note that p = 43 is outside the K* regime C < (p−1)/t.
6. State the side conditions wherever K*e is applied:
   - §3 split conics: cap ≥ min(m/2, κ_2(p)/e);
   - §5(c): add the condition C < (p−1)/(et);
   - define "cs:m"/"cn:m" as the cyclic parts of the repo groups csd:m/cnd:m.
7. Mixed torus (§3, §7, TRIED_LOG draft and lead summary):
   - say explicitly that W15 Theorem T settles the W26 cases with d > C² only;
   - the W26 runs with p/4 ≤ d ≤ C² remain uncertified solver verdicts;
   - remove "turns the uncertified verdict into a theorem" without that qualifier.
8. Theorem K* summary and TRIED_LOG outcome:
   - add "known in substance: K*0 + K*1 + AGY Thm 3.1 give K* for bounded t (ineffective)";
   - say the new content is the explicit κ_t, uniformity for t = o(log p), and coverage of the non-K_r groups;
   - change "not reviewed" to "reviewed (this review): no gap found in K*0–K*4 at sketch level".
9. Moment LP (§4, TRIED_LOG draft):
   - add that the C = 11, j0 = 6 entry has a numerical margin of only ≈ 3·10⁻⁵ (relative), so it needs an exact certificate;
   - the j0 table is a grid scan, not a certificate.
10. §5: "five cases" means four disjoint cases (unipotent, mixed torus, split torus, Singer) plus the remark that any group of bounded order is unrestricted. Reword the lead summary accordingly.

SURVIVES AS ROUTE TO PROOF: no
