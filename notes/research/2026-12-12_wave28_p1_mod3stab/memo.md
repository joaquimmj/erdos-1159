# Wave 28, program P1: mod-r load stability (TRIED_LOG id W28-p1-mod3stab)

Date: 2026-12-12. Scope: untried item "mod-3 / mod-r load stability" from W16-nearcube, W14-tangents-M3, W13-galois and W1-A05-window, combined with Szőnyi–Weiner-type prime-field results; and a test of the 2/3 barrier on the repo's verified witnesses (caps 4..9).

Labels: **[SOLID]** proved here and checked numerically; **[DATA]** computation on repo witnesses, exact; **[HEURISTIC]** argued, not proved; **[REFUTED]** a statement shown false.

Adversarial review: `review.md` in this directory. This version applies its required edits.

## 0. Summary

- Target statement (T-P1, C = 4). For p ≥ 13 prime, no S ⊂ PG(2,p) has |S ∩ L| ≡ 1 (mod 3) for all lines L outside a set of at most f(|S|) + K lines, where f(s) is the standard-equation count of defect lines. With K = 0 this is exactly A03 at p (no cap-4 set). A stability version would have K ≥ 1.
- Main finding [SOLID]: for C = 4, "mod-3 load stability" is automatic and carries no information beyond the standard equations. The mod-3 exception count is E(S) = f(s) + Σ_L g(|S ∩ L|), where g ≥ 0 and g vanishes exactly on {1,2,3,4} (identity I1). So T-P1 with slack K is the statement "every S of PG(2,p) has cap-4 violation cost ≥ K + 1". That is a quantitative form of A03 itself, not an intermediate step. Here f(s) is the W1-A03-T1 count and I1 is of the moment-penalty type of W3-supersat4 T1/T4.
- The whole mod-r linear layer, for any prime r ∤ q, is Lemma 0 of W1-A05, generalised (Prop 1); it is a consequence of the Smith normal form of A, already in the repo (W12-radon P3, W26 lattice Λ, W13-galois Th. 1; classical, Black–List). It depends only on q mod r and holds in every projective plane of order q. Cap-4 sets exist at q = 5, 7, 8, 11, 16, so a P1 proof needs an ingredient that is false in PG(2,8) and PG(2,16) (as already stated in W3-supersat4 O1 and the W1-A03 memo §2).
- Where it breaks:
  - (i) The stability step is vacuous: the hypothesis is the moment identity.
  - (ii) The relative-slack version E ≤ f(s) + K with a constant K ≥ 12 is false at p = 13: the repo near-misses have excess 12 and 15. The absolute form E ≤ c·p logged in TRIED_LOG (untried #11, W16-nearcube) is not refuted at p = 13, but it implies A03 and is false at q = 7, 8, 11, 16, so it is a strengthening of A03, not an intermediate step (Cor 1).
  - (iii) The Szőnyi–Weiner/Blokhuis step needs a dual blocking set of size < 3(p+1)/2. The mod-3 defect set has size f(s) = 3p − 2 + (5δ − δ²)/2 at s = 2p + δ, about twice that threshold in the middle of the window; only near the window ends, which W1-A05 already trims, is it smaller. This restates the W1-A05 conclusion (Prop 2).
  - (iv) Combining with the Rédei polynomial gives W16-nearcube. Its first-order discriminant count is equivalent to the tangent bound t1′ ≤ d(d−1) + p(p−d) (identity I2), a per-P0 restatement of the closed-form count of W17-abc P5, which already explains the 2/3 barrier.
- C ≥ 5 [DATA, REFUTED as a general-C programme]: on 475 invariant-distinct verified witnesses (caps 5..9, p up to 1229), every residue pattern mod r = 2..5 has Θ(p²) exceptional lines: at least 0.30–0.47 p² for one class and 0.14–0.32 p² for the best pair of classes, at the largest p of each cap. The Rédei ratio ρ is 0.21–0.38 for s ≥ 2.4p and empirically matches the ratio of a random set of the same size.

**ROUTE TO PROOF: no.** For C = 4 the mod-3 "stability" is identical to the standard equations (identity I1). Its exact (K = 0) form is A03 itself. Its relative-slack form with constant K ≥ 12 is false at p = 13; its absolute form (≤ c·p exceptional lines) is not refuted at p = 13 but is strictly stronger than A03 and false at q = 7, 8, 11, 16. The prime-field structure theorems it was meant to feed apply only to defect sets of size below 3(p+1)/2, about half the size forced in the middle of the window (as in W1-A05).

## 1. Setting

Π is a projective plane of order q, N = q² + q + 1, and A is the line × point incidence matrix. S is a point set with s = |S| and load vector y = A·1_S, and t_i = #{L : y_L = i}. In every projective plane, AᵀA = qI + J, Σ y = s(q+1) and Σ y(y−1) = s(s−1).

## 2. Results

### Prop 1 (mod-r linear layer = generalised Lemma 0) [SOLID]

Let r be a prime with r ∤ q. Then for every point P:

  q·[P ∈ S] = Σ_{L∋P} y_L − s (an integer identity, from AᵀA = qI + J),

so the loads mod r determine S mod r, given s mod r (when r | q+1 the two values of W below are s and s − 1 mod r, and s mod r is not determined by y mod r). Write ȳ = c·1 + e over F_r and W_e(P) = Σ_{L∋P} e_L. Then W_e(P) ≡ s − c(q+1) off S, and W_e(P) ≡ s − c(q+1) + q on S. The other r − 2 residues never occur.

- If r ∤ q+1, A is invertible mod r: det(A)² = (q+1)² q^{N−1}. Every ȳ is then the image of a unique x̄, and the only constraint is the nonlinear one, that x̄ takes values in {0,1}.
- If r | q+1, the image of A mod r is {Σȳ ≡ 0}. The left kernel is spanned by 1, because rank AAᵀ = N − 1. The extra congruence Σ_L e_L ≡ −c is implied by Σy = s(q+1) (Σe = s(q+1) − cN ≡ −c, as N ≡ 1 mod r), so it adds nothing.

For r = 3, c = 1 this is exactly Lemma 0 of W1-A05: W = a2 + 2a3 ≡ s − 1 on S and ≡ s − q − 1 off S. Prior work: elementary; it follows from the Smith normal form of A, already in the repo (W12-radon P3, lattice exponent p(p+1); W26 lattice Λ = A·Z^N = {y : y mod p ∈ C_p, (p+1) | Σy}; W13-galois Th. 1), and is classical (Black–List). Check: the identity was tested at every point of every witness and at 200 random points per witness, with 0 failures (`checkW` column of `data/load_patterns.tsv`).

### Identity I1 (mod-3 excess = cap-4 violation cost) [SOLID]

Let E(S) = #{L : y_L ≢ 1 mod 3} and f(s) = −½ Σ_L (y_L − 1)(y_L − 4) = −½ (s(q+s) − 5s(q+1) + 4N). The quantity f(s) depends on s only; it is the W1-A03-T1 count, 8f = 24q + 9 − (2s − 4q − 5)². Then

  E(S) − f(s) = Σ_L g(y_L),  g(y) = [y ≢ 1 (mod 3)] + (y−1)(y−4)/2.

Values of g: g(1) = g(2) = g(3) = g(4) = 0, g(0) = 3, g(5) = 3, g(6) = 6, g(7) = 9, g(8) = 15, and g(y) > 0 for every y ∉ {1,..,4}. Moreover g(y) ≡ 0 (mod 3) for every y, so Σg ∈ 3Z and E(S) ≡ f(s) (mod 3).

This is a member of the moment-penalty family of W3-supersat4 T1/T4 (Kt0 = Φ_K + Σ(i−1)(K−i)t_i).

- *Proof.* Sum the definition of g over all lines. For g ≥ 0: y ≡ 1 (mod 3) with y ∉ {1,4} gives y = 7, 10, … where (y−1)(y−4) > 0. Otherwise the indicator is 1, and the quadratic term is −1 at y = 2, 3 and ≥ 2 at y = 0 or y ≥ 5. ∎
- *Consequences.*
  - (a) For a cap-4 set, E = f(s) ≤ (24q+9)/8 exactly, so the "stability" is automatic.
  - (b) E(S) ≤ f(s) + K ⇔ Σ g(y_L) ≤ K. So mod-3 stability with slack K is the same as near-cap-4 sets of violation cost ≤ K, which is related to the e_4 quantity of W1-A13 and W2-eK: they coincide (Σg = 3t0) on sets with max load ≤ 4, so min Σg ≤ 3·(min t0 at max load ≤ 4); in general Σg also charges overloaded lines. For K = 0 it is the cap-4 problem. Since Σg ∈ 3Z, slack K ∈ {1, 2} is equivalent to K = 0, and the near-miss costs 12 and 15 below are 3·4 and 3·5.
  - (c) For a fixed prime, T-P1 with K = 0 is exactly "c(PG(2,p)) ≥ 5".
- *Checks* (`data/mod3_excess.tsv`): all 7 cap-4 sets (p = 5, 7, 11) have E − f = 0. The near-misses at p = 13 (`results/q13_nearmiss`) have excess 12 (arc with 4 external lines) and 15 (one 8-secant). Illés–Pisinger cap 5 at p = 13 has 18, q13_cap5 57, q17_cap5 156, p41_K5 936 and the p = 461 cap-8 set 445380. I1 holds in all 14 cases.

### Cor 1 (relative-slack P1 with constant K ≥ 12 is false at p = 13) [SOLID] (refutes robust P1)

Any statement of the form "E(S) ≤ f(s) + K is impossible in PG(2,p) for p ≥ 13" is false for every constant K ≥ 12, by the two repo near-misses (review annealing at p = 13 found two further sets with Σg = 12). K ∈ {3, 6, 9}, and K(p) with K(13) < 12 growing with p, are not refuted. In particular a Szőnyi–Weiner-*stability* statement ("few exceptional lines ⇒ structure"), which tolerates O(p) exceptions, cannot by itself separate cap-4 sets from these near-misses.

*Absolute form.* The form logged in TRIED_LOG (untried #11) and W16-nearcube ("except on ≤ 3p lines") is an absolute threshold E(S) ≤ c·p, not f(s) + K. It is not refuted at p = 13: the near-misses have E = 52 and 55 > (24p+9)/8 ≈ 40.1, and the review's annealing found min E = 51 over sets that are not line-like (max load ≤ 4, 7, 10). It implies A03 (a cap-4 set has E = f(s) ≤ (24q+9)/8), and it is false at q = 7, 8, 11, 16 (cap-4 sets there), so it still needs primality. It is a strengthening of A03, not an intermediate step.

[HEURISTIC] The repo's e_4 upper bounds (W2-eK, growing like c·p² up to p = 61) suggest the minimum violation cost grows with p, but no lower bound is known for any prime.

### Prop 2 (the Szőnyi–Weiner interface) [SOLID computation, HEURISTIC conclusion]

At s = 2p + δ, f(s) = 3p − 2 + (5δ − δ²)/2 (from I1 with q = p).

- Across the window |s − (2p + 5/2)| ≤ ½√(16p+17), the defect set D has size f(s) between p − 1, at the ends (this is how W1-A03-T1, D ≥ q − 1, defines the window), and about 3p + 1 in the middle. The lower bound 3(p+1)/2 is W1-A05 Thm 2 and holds in case (A) only.
- In case (A) of W1-A05 (s ≡ 1 − p mod 3), D is a dual blocking set. The prime-field theorems — Blokhuis: blocking sets of PG(2,p) with fewer than 3(p+1)/2 points contain a line; Szőnyi–Weiner mod-p results and their stability versions — need either size < 3(p+1)/2 or a mod-p load condition.
- The size condition fails by a factor of about 2 in the middle of the window. The mod-p condition never holds for loads ≤ 4 < p (W1-A05 Prop V).
- So the SW step can only trim the window ends, which W1-A05 Thms 2–3 already do.
- [HEURISTIC] There is no structure theory for blocking sets of PG(2,p) of size about 3p, and the weighted mod-3 condition (W_e avoids one residue) is satisfied by simple configurations such as two pencils, so it does not create one.
- This restates the W1-A05 memo's conclusion (isolated obstruction: no structure theory for dual blocking sets of PG(2,p) of size between 1.5p and 3p) together with its Prop V.

### Prop 3 (field-agnostic within the residue class) [SOLID]

Prop 1, I1 and the standard equations hold verbatim in every projective plane of order q, and depend on q only through q mod 3 (and the size window). Cap-4 sets exist for q ≡ 1 mod 3 at q = 7 (BBW 12-set and the s = 16, 17, 19, 20 test sets) and at q = 16 (`wave25_nondesarguesian/witnesses/PG16_c4.txt`, 39 points, checked in wave 25 and re-checked in `review.md`: loads {1:117, 2:39, 4:117}, E = f = 39). They exist for q ≡ 2 at q = 5, 8 (Béres–Illés 1993, 18 points, PRIOR_ART.md) and 11. Hence (as already stated in W3-supersat4 O1 and the W1-A03 memo §2):

- a proof through P1 must use an ingredient that is false in PG(2,8) and PG(2,16), such as primality or q ≥ q0;
- a P1 proof must use 3 ∤ q (Lemma 0); this removes q = 3^r but not q = 8, 16 (at q = 9 the Baer subplane and the Hermitian unital have E = f = 0, so mod 3 is unavailable there only because Prop 1 needs 3 ∤ q);
- but mod 3 treats PG(2,p), PG(2,4^k), PG(2,2^{2k+1}) and non-Desarguesian planes alike.

Whether c(PG(2,4^k)) = 4 for large k is open in the repo (PG(2,64) ≤ 5 is known). A cap-4 family there would be a hard barrier for any mod-3 + counting route.

### Identity I2 (closed form of the first-order Rédei discriminant count; the 2/3 barrier) [SOLID]

Let S be blocking in PG(2,p) and P0 ∈ S lie on a tangent ℓ∞, with d = s − p − 1. The fibre-wise lower bound ord_m Disc_T G ≥ Σ_b (k_b − 1) (W16 Prop C), summed over the p directions, gives Σ_{L∌P0} (y_L − 2)_+ ≤ d(d−1). Since Σ_{L∌P0} y_L = p(s−1) and all loads are ≥ 1,

  Σ_{L∌P0} (y_L − 2)_+ = p(d − p) + t1′(P0),

where t1′ is the number of tangents not through P0. So the discriminant inequality is exactly the tangent bound **t1′ ≤ d(d−1) + p(p − d)**, a statement about (s, t1) only.

Hypothesis: the step Σ_m ord_m Disc_T G ≤ d(d−1) needs Disc_T G ≢ 0, i.e. G squarefree (see paper.tex Lemma Δ and W17-abc for the hypotheses under which this is proved, including e ≤ p − 2 and minimality where used). The identity itself is unconditional.

For a cap-4 set at s = 2p the standard equations give t1 = (2p² − 4p + 8 + t3)/3 and t4 = ((p−1)² − t3)/3, against the bound p² − 2p + 2. The ratio tends to 2/3. This is the "2/3 barrier" in closed form; it is consistent with W18-nonrational ("deg E is a function of rational counts"). Cf. W17-abc P5 (closed-form count over all p fibres, (2/3)(pd − E) ≤ d² − d, i.e. s ≥ 5p/3, "the same 2/3 barrier W16 found") and the W16 identity 4t1 − 2(t3 + t4) = s² − (6q+7)s + 10N; the t1′ form is a restatement. Check: I2 was verified for every admissible P0 of every blocking set in `data/mod3_excess.tsv`.

### Data D1 (2/3 barrier and residue patterns on verified witnesses) [DATA]

Inputs: 553 files in triple format, pinned in `data/inputs.txt` (475 invariant-distinct blocking sets, deduplicated on (p, s, off, ex3/p); 5 non-blocking p = 13 model files are excluded from the table; Prop 1 identity verified on all). ρ = (p(d−p) + t1′)/(d(d−1)) is given as min..max over P0. "rand" is a uniform random set of the same size, seeded per file (mostly not blocking, so I2 does not apply to it; empirical comparison only). Exceptions are counted at the largest p of each cap.

| C | sets | p range | s/p | ρ | ρ(rand) | min_{r≤5,c} exceptions / p² | best residue pair / p² |
|---|---|---|---|---|---|---|---|
| 4 | 7 | 5..11 | 1.80–2.86 | 0.36–1.00 | 0.32–0.61 | 0.17 (p = 11) | 0.00 (t2 = 0) |
| 5 | 385 | 11..43 | 1.62–3.46 | 0.28–1.00 | 0.27–0.93 | 0.30 (p = 43) | 0.14 |
| 6 | 15 | 13..79 | 2.74–3.91 | 0.24–0.35 | 0.24–0.35 | 0.39 (p = 79) | 0.24 |
| 7 | 20 | 59..197 | 2.44–3.99 | 0.24–0.38 | 0.23–0.40 | 0.32 (p = 197) | 0.18 |
| 8 | 40 | 151..461 | 3.37–4.17 | 0.23–0.27 | 0.23–0.24 | 0.40 (p = 461) | 0.28 |
| 9 | 8 | 401..1229 | 3.93–4.38 | 0.21–0.24 | – | 0.47 (p = 1229) | 0.32 |

Readings:

- ρ reaches 1 (the discriminant count is tight) only for small sets, s ≤ 1.7p at p ≤ 13 (PG2_5 cap 4 with 9 points; p = 13 cap 5 with 21 points). This is the Rédei regime s < 2p.
- For s ≥ 2.4p, ρ is between 0.21 and 0.38 and matches random sets empirically (ρ depends only on s, t1′ and the pencil of P0 by I2, but the random sets are mostly not blocking, so I2 does not apply to them). The barrier is worse than 2/3 for larger caps.
- The fraction of off-cube fibre degree, φ3 = Σ((y−1) mod 3)/Σ(y−1), is 0.25–0.62 for all caps ≥ 5. So there is no near-cube (W16) structure beyond C = 4, where φ3 = O(1/p).
- Lines with load ∉ {1, C} make up 0.43–0.87 p². In general, #{y ∉ {1,C}} ≥ 4Q_C(s)/(C−1)² with Q_C(s) = −p²(α² − Cα + C) + O(p) at s = αp (measured Q_C/p² from 0.8 to 11.3). This is Θ(p²) in the interior of the window [SOLID].
- So the general-C version of P1 (a fixed residue pattern except on O(p) lines) is false on all witnesses [REFUTED for the witnesses; the window-end case is open and amounts to a prime-field stability version of the (1,n)-set classification (recalled from the literature, not rechecked here), see §3].

## 3. What remains (untried after this memo)

1. A lower bound on the near-cap-4 violation cost min_S Σ g(y_L) that grows with p (I1 shows this is the same as relative-slack P1). Not new: already logged as W2-eK (structured-class proof of e_4 ≥ cq²), the W3-supersat4 T5 requirement β4 ≥ p^{2−o(1)}, and the concurrent W28-p4 violfloor. Data so far: upper bounds only (W2-eK).
2. Window-end stability for C ≥ 5: sets with loads in {1, C} except on o(p²) lines in PG(2,p). The exact case is the classification of sets of type (1,n) (Baer subplanes and unitals only, so impossible for prime p). A stability version for prime p was not found in the repo, and witnesses do not live there.
3. c(PG(2,4^k)) for k ≥ 3, as the decisive test of whether mod-3 + counting could ever suffice (this question follows from W3-supersat4 O1).

## 4. Files

- `scripts/plane.py`: indexing and loads in PG(2,p).
- `scripts/load_patterns.py`: residue patterns, φ_r, Rédei ρ, the Prop 1 identity check and the random baseline.
- `scripts/mod3_excess.py`: checks of I1 and I2.
- `scripts/summarize.py`: produces the table above.
- `scripts/run.sh`: reproduces everything from the repo root (about 1 CPU-minute at nice 19), from the pinned input list.
- `data/inputs.txt`: the 553 input witness paths (repo-relative).
- `data/load_patterns.tsv`, `data/summary.txt`, `data/mod3_excess.tsv`: outputs.

Compute used: about 1 CPU-minute per full run (load_patterns.py 50–52 s), one core, nice 19.

## 5. TRIED_LOG entry draft

```
### W28-p1-mod3stab — Mod-r load stability for cap-C sets (P1), Szőnyi–Weiner interface, 2/3 barrier on witnesses
- **Wave / dir:** wave 28, 2026-12-12_wave28_p1_mod3stab
- **Direction:** NO (lower bound): obstruction + data
- **Method & exact parameters:**
  - Prop 1: mod-r layer for any prime r ∤ q (q·1_S = Aᵀy − s): loads mod r ⇔ S mod r (given s mod r when r | q+1); A invertible mod r iff r ∤ q+1, else the extra congruence Σe ≡ −c is implied by Σy = s(q+1). Generalises W1-A05 Lemma 0; a consequence of the SNF of A (W12-radon P3, W26 lattice Λ, W13-galois Th. 1; Black–List).
  - I1: E(S) := #{y ≢ 1 mod 3} = f(s) + Σ_L g(y_L), g = [y≢1] + (y−1)(y−4)/2 ≥ 0, zero exactly on {1..4}, g ≡ 0 (mod 3). f(s) is the W1-A03-T1 count; moment-penalty form as in W3-supersat4 T1/T4.
  - Cor 1: relative-slack P1 (E ≤ f(s) + K) with constant K ≥ 12 false at p = 13 (results/q13_nearmiss, excess 12 and 15). Absolute form E ≤ c·p (untried #11, W16-nearcube) not refuted at p = 13 (E = 52, 55 > 40; review annealing min E = 51) but stronger than A03 and false at q = 7, 8, 11, 16.
  - Prop 2: f(2p+δ) = 3p − 2 + (5δ−δ²)/2, about 2× the Blokhuis/Szőnyi–Weiner threshold 3(p+1)/2 mid-window, p − 1 at the window ends. Restatement of W1-A05 (no structure theory for dual blocking sets of size 1.5p–3p).
  - Prop 3: field-agnostic within q mod 3 (cap 4 at q = 5, 7, 8, 11, 16). Restatement of W3-supersat4 O1 and W1-A03 memo §2.
  - I2: the first-order Rédei discriminant count (assuming Disc_T G ≢ 0) ⇔ t1′(P0) ≤ d(d−1) + p(p−d); per-P0 restatement of W17-abc P5 and the W16 identity (2/3 barrier).
  - Data: 553 witness files pinned in data/inputs.txt (475 invariant-distinct; caps 4..9; p = 5..1229): residue-class exceptions mod r = 2..5, φ_r, ρ vs random baseline seeded per file. Compute: about 1 CPU-minute per run, one core, nice 19.
- **Outcome:**
  - Prop 1, I1, I2 SOLID (elementary; I1 and I2 checked on 14 sets, Prop 1 identity on all 553); none of them new to the repo (see citations above).
  - For C = 4, mod-3 stability is automatic and P1 with slack K ⇔ violation cost ≥ K+1 (a quantitative A03, not an intermediate step); K ∈ {1, 2} ⇔ K = 0.
  - For C ≥ 5: Θ(p²) exceptions to every residue pattern (0.30–0.47 p² for one class, 0.14–0.32 p² for the best pair), ρ = 0.21–0.38 for s ≥ 2.4p (empirically equal to random sets); ρ = 1 only for s ≤ 1.7p, p ≤ 13.
  - Reviewed (adversarial, review.md): mathematics confirmed; novelty claims for Prop 1 and I2 withdrawn; Prop 2 window-end size corrected; Cor 1 restricted to the relative form. SURVIVES AS ROUTE TO PROOF: no.
- **Why it stopped:** P1 is circular for C = 4; its relative-slack form with constant K ≥ 12 is refuted at p = 13 and its absolute form (≤ c·p exceptional lines) is strictly stronger than A03 and false at q = 7, 8, 11, 16; it is false for C ≥ 5 on witnesses; and the SW step needs defect sets of half the forced size (as in W1-A05). ROUTE TO PROOF: no.
- **Untried variants:** lower bound on min violation cost Σg growing with p (already logged: W2-eK, W3-supersat4 T5, W28-p4 violfloor); window-end (1,C)-stability for prime p (stability version of the (1,n)-set classification); c(PG(2,4^k)), k ≥ 3, as a test of mod-3 + counting (follows from W3-supersat4 O1); mod-r layer for r | p−1 combined with multiplicative characters (not tried).
```
