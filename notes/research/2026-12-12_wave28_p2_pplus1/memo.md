# Wave 28, program P2: where p+1 enters (nonlinear and mod-r invariants)

Date: 12 December 2026. Lead W28-p2-pplus1. Untried item 12 (nonlinear mod-r identity with r | p+1) combined
with wave 26 (lattice Λ = A·Z^N). Labels: **solid** (proved and checked numerically), **heuristic**, **refuted**.
Novelty is stated only as "not found in the repo". Scripts are in `scripts/`; outputs `*.out` next to them;
witnesses in `witnesses/`. Compute: one core, nice 19, about 24 min in total (Ryser permanent 6 min, SA 17 min,
the rest under 1 min).

Notation: S ⊂ PG(2,p) with indicator m ∈ {0,1}^N, s = |S|, loads y = A m (A is the line–point incidence matrix),
pencil sum π_P(y) = Σ_{L∋P} y_L = s + p·m_P. R1 = integer m of any sign with y ∈ [1,C]^N (wave 26).

## 0. Targeted theorem and verdict

Target (T): *for infinitely many primes p there is r | p+1 with r → ∞ such that every T ⊂ PG(2,p) has a line with
|T∩L| ≡ 0 (mod r).* (T) implies c(p) ≥ r, hence NO for #1159. This is the most direct form of "a nonlinear identity
that uses r | p+1", because mod r the 0/1 structure is fully visible (§2).

Verdict: B_3(p) is false for every p ≡ 2 mod 3 (Lemma M3′, §3, solid), giving only c ≥ 3; (T) itself needs r → ∞.
For r ≥ 5 the route is **blocked by three obstructions** (a judgement, not a refutation of (T)). (a) Field-agnostic
versions are false at q = 3^k (§4); this refutes only field-agnostic proofs of (T). (b) The relaxation already fails
at a small prime: there is a T ⊂ PG(2,19) with no load ≡ 0 mod 5 (§5, verified). This refutes only the uniform
version (B_5(p) false for all p ≡ 4 mod 5), not (T), which needs only infinitely many p. (c) Its only algebraic handle
(Combinatorial Nullstellensatz / permanent lemma) points to the YES side, and no tool for several forbidden residues
is known (§4; heuristic). The μ_{p+1}-valued multiplicative invariants
(Rédei polynomial at imaginary lines, norms F_{p²} → F_p, Segre-type products) are weight-linear and carry nothing
beyond Λ (§1, solid).

## 1. Multiplicative invariants valued in μ_{p+1} are weight-linear (solid)

**Formula F (solid; proof elementary; not found in the repo).** Let P ∉ S, let u0 ≠ u1 be real lines through P,
t ∈ F_{p²} \ F_p and u = u0 + t·u1, an imaginary line. Then:
- u contains exactly one real point, namely P;
- ζ_t : L ↦ (t − μ_L)^{p−1} is a bijection from the pencil at P (≅ PG(1,p), L = u1 ↦ 1) onto μ_{p+1} ⊂ F_{p²}^*.
  Here μ_L = −⟨Q,u0⟩/⟨Q,u1⟩ for any Q ∈ L \ {P}.
- The Rédei polynomial R(X) = ∏_{Q∈S}⟨Q,X⟩ satisfies R(u)^{p−1} = ∏_{L∋P, L≠u1} ζ_t(L)^{y_L}.

Proof: ⟨Q,u⟩ = ⟨Q,u1⟩(t − μ_Q), and ⟨Q,u1⟩^{p−1} = 1 when ⟨Q,u1⟩ ≠ 0. For ⟨Q,u1⟩ = 0, the factor is
⟨Q,u0⟩^{p−1} = 1. Check (`redei_fp2.py`): 60/60, 60/60, 60/60, 25/25 random (S, P, u0, u1, t) at p = 5, 7, 11, 13.

So R(u)^{p−1} = g^{Σ_j j·f_P(j)}: the "first moment" of the pencil load function on the cyclic group μ_{p+1}.

**Proposition A (solid; trivial once stated).** Let Φ : Z^{points} → G be any homomorphism into an abelian group.
Examples: R(u)^{p−1} above, any F_{p²}^*/F_p^* ≅ μ_{p+1} product, Segre/Menelaus products (W14-segre-glt T3), linear
sums mod p+1. Then:
- Φ(m) = Φ(A^{−1}y) is a function of y on Λ, because A : Z^N → Λ is a bijection;
- every identity Φ(1_S) = Ψ(y_S) with Ψ a homomorphism that holds for all S holds for every m ∈ Z^N, since the
  singletons generate Z^N;
- hence it holds on every R1 point and cannot separate R1 from {0,1}. (For signed m, the hypothesis P ∉ S of
  Formula F becomes m_P = 0.)

This extends W13-galois Th. 1 and W14-segre-glt T3 from F_q^* and Z/p² values to μ_{p+1}-valued (Hermitian/norm)
products. The only sources of information beyond Λ are nonlinear in m, i.e. they use m_P² = m_P; equivalently
π_P ∈ {s, s+p}.

## 2. The mod-r picture for r | p+1 (solid; proofs one line; partly in the repo)

Proposition B. Let r | p+1, r ≥ 2.
1. AᵀA = pI + J ≡ J − I (mod r). Hence ker(A mod r) = ⟨1⟩ (if Am ≡ 0 then (Σm)1 − m ≡ 0) and the image of A mod r
   is {y : Σy ≡ 0}, by counting.
2. Aᵀy ≡ s − m (mod r): the mod-r loads determine m up to adding a constant. For r ≥ 3, T ↦ (|T∩L| mod r)_L is
   injective on subsets except that ∅ and the full plane share the zero load vector (ker = ⟨1⟩, since
   A·1 = (p+1)·1). For r = 2 it is injective up to complement.
3. "No load ≡ 0 mod r" is preserved by complementation, since |T^c ∩ L| = p+1 − |T∩L|.
4. A residue vector y is the load vector of a set iff Σy ≡ 0 and Aᵀy takes values in {t, t−1} only.

Check (`check_modr.py`, `check_modr.out`), at p = 5, 7, 11, 13, 17, 19 and every divisor r of p+1:
- AᵀA ≡ J − I (mod r) and A·1 ≡ 0;
- rank_r A = N − 1 for every prime r;
- recovery of T from its loads mod r: 0 failures in 200 random sets per (p, r) (the (∅, full plane) pair is
  handled as the expected exception).

Novelty: rank_3 A = N − 1 for p ≡ 2 mod 3 is W3-supersat4 O3; the kernel/shift picture (Σ mod (p+1), Smith form) is
in W12-radon P3, W13-galois and W26-coding-schur. Only the explicit mod-r injectivity and complement statements
(items 2–3) are not found in the repo; they are one-liners.

So mod-(p+1) or mod-r data lose no information about T (unlike mod p, where y ≡ 1 is met by a line, W26). The
obstacle is provability, not information. B_r(p) denotes "some T ⊂ PG(2,p) has no load ≡ 0 mod r".
- B_r(p) false ⇒ c(p) ≥ r.
- B_r(p) true whenever r > c(p).

## 3. r = 3 works but gives only c ≥ 3 (solid)

**Lemma M3′.** If p ≡ 2 (mod 3), every T ⊂ PG(2,p) has a line with |T∩L| ≡ 0 (mod 3). This holds in every
projective plane of order q ≡ 2 mod 3.

Proof: if not, x_L² ≡ 1 for every line, so Σx_L² ≡ N = q²+q+1 ≡ 1. The second moment gives
Σx_L² = s(q+s) ≡ s(s−1) ∈ {0, 2} (mod 3), a contradiction.

- Check: holds on 2000 random sets each at p = 5, 11, 17 (`check_modr.out`).
- It generalises the "t3 ≥ 1 for cap-4 sets, q ≡ 2 mod 3" consequence of W14-tangents-M3 to arbitrary sets.
  This is folklore level; it is weaker than the moment bound c ≥ 4.

**Fermat congruences for prime r ≥ 5 are tautological on box solutions (first half solid, second half heuristic).**
- If every load lies in [1, C] with C < r, then Σ_L x_L^{r−1} ≡ N holds identically in the load distribution (n_i).
- (Heuristic.) Written through collinear j-subset counts κ_j, the congruence links κ_3, …, κ_C. These are not
  fixed by the standard equations, so we expect no contradiction beyond the two moments; this is not proved or
  computed. Same tautology as W26-arith-momentLP.
- For r = 3 the argument works only because κ_2 = C(s,2) is the sole term.

## 4. Barriers for r ≥ 5 ((a), (b) solid; (c) heuristic)

**(a) Field-agnostic mod-r arguments cannot reach c ≥ 5.** This is the specialisation to mod-r arguments of the
existing field-agnostic barrier (W1-A06 T3, W3-supersat4 O1, W24-lowerbound-judgement row: any field-agnostic
argument is capped by c(PG(2,3^k)) = 4), not a new barrier.
- For every k ≥ 2, 3^k + 1 is not a power of 2 (3^k + 1 ≡ 2 mod 4 for k even and ≡ 4 mod 8 for k odd), and
  3 ∤ 3^k + 1, so 3^k + 1 has a prime divisor r ≥ 5.
- The cap-4 sets of PG(2,3^k) (repo fact c = 4 for k ≥ 2) have all loads in [1,4], so B_r(3^k) holds.
- Example checked (`unital9.py`): the Hermitian unital of PG(2,9) has loads {1, 4} and no load ≡ 0 mod 5, with
  5 | 10. The Baer subplane of PG(2,9) (13 points, loads {1, 4}) is a second witness. Smallest prime r ≥ 5 dividing 3^k+1, k = 2..12: 5, 7, 41, 61, 5, 547, 17, 7, 5, 67, 41.
- Consequence: any proof of "B_r false" must use the prime field (C_p or the Smith form at p prime), not only
  r | q+1.

**(b) Permanent lemma.** Alon's permanent lemma (Combinatorial Nullstellensatz, 1999) applied to the N×N matrix A
over F_r (r prime; for composite r apply it to a prime factor) says: if per(A) ≢ 0 (mod r) then B_r(p) holds. Equivalently, B_r(p) false ⇒ per(A_{PG(2,p)}) ≡ 0 (mod r).
- So the only general algebraic tool for "one forbidden residue per line" points to the YES side.
- A NO proof via (T) would need per(A) ≡ 0 mod r for r | p+1, r → ∞. Permanents mod r ≠ 2 are #P-hard in general,
  so this is computable only for tiny p.
- Data (`permmod.c`, Ryser, `permmod.out`): per(A) mod (2, 3, 5, 7, 11, 13) is
  - (0, 0, 4, 3, 2, 11) at q = 2 (per = 24);
  - (0, 0, 2, 2, 2, 4) at q = 3 (per = 3852);
  - (0, 0, 0, 3, 3, 7) at q = 5 (per = 4598378639550).
- The value 0 mod 3 at q = 5 (and at q = 2) is exactly what Lemma M3′ predicts. The value 0 mod 2 at odd q is the
  parity argument: no sets of odd type.
- Corollary of M3′ (solid, by the lemma): per(A_{PG(2,p)}) ≡ 0 (mod 3) for every p ≡ 2 (mod 3). Not found in the
  repo; whether it is in the literature was not checked.
- per ≡ 0 mod r is necessary but not sufficient for "B_r false": at q = 3, per = 3852 ≡ 0 mod 3, yet 209 subsets of
  PG(2,3) have no load ≡ 0 mod 3 (exhaustive). So computing per(A) mod r can only kill the route, never support it.

**(c) Only one residue per line (heuristic).** The Nullstellensatz handles one forbidden residue per line only. The degree of
∏_L ∏_{b∈B_L}(ℓ_L − b) is N·|B_L|, which exceeds the cube degree N as soon as |B_L| ≥ 2. So "loads in {1..C} mod r"
with C < r−1 has no comparable tool known to us; this is a judgement, not a theorem.

## 5. Numerical test of B_r against the cap problem (SA, heuristic; witnesses verified)

Setup:
- Simulated annealing (`sa_modr.c`, `run_sa.sh`, `run_sa.out`), point flips, 20–60 s per instance, one seed.
- Objective: number of lines with load ≡ 0 mod r (B), or with load outside [1,c] (cap).
- Witnesses re-checked by an independent Python checker (`verify_modr.py`, `verify_modr.out`).

| p | B_r found (|T|, load set) | cap runs (same SA) |
|---|---|---|
| 7 | B_4: yes, 17 pts, loads {1,2,3,5,6,7} | — |
| 11 | B_4: yes, 71 pts, loads {3,5,6,7,9,10,11} | cap 4: best cost 1 (known to exist; SA weak) |
| 19 | **B_5: yes, 175 pts, loads {3,4,6..9,11..14}**; B_4: cost 3 | cap 4: cost 1 |
| 23 | B_4: cost 10 | — |
| 29 | B_5: cost 8 | cap 5: cost 1 |
| 59, 79, 109, 139, 199 | B_5/B_6/B_7/B_4: cost 75–5738 (SA drifts to density 1/2) | cap 5–7: cost 1 (607 at 199) |

Reading:
- **Solid (verified witnesses):**
  - B_4(7) and B_4(11) hold, so mod 4 cannot even give c ≥ 4 at those primes; the moments do.
  - **B_5(19) holds**, so no mod-5 argument can prove c(19) ≥ 5.
  - The B_5(19) witness has density ≈ 0.46 and loads far from the blocking range. "Avoid one residue class" is
    met by large, load-spread sets, a regime unrelated to the cap problem; the complement symmetry of §2 makes
    density 1/2 natural.
- **Not evidence:** the failures at p ≥ 23. The SA is weak (it also misses the known cap-4 set at p = 11 and
  cap-5 sets at 29 and 59), and it wanders to half density for B_r. An independent tabu search (review) also failed:
  B_4(23) best 14 violated lines, B_5(29) best 13. So the r ≥ 5 evidence is p = 19 only. B_4(23) and B_5(29) remain
  open; if B_5(29) is false then c(29) = 5, since cap-5 sets are known at 29.

## 6. What remains, and judgement

- Everything weight-linear (any modulus, including μ_{p+1}-valued Hermitian/norm/Rédei products): blind beyond Λ
  (§1).
- Mod-r with r | p+1: complete information (§2) but no usable identity. M3′ is the only one and stops at c ≥ 3.
  Fermat congruences are tautological on boxes. Field-agnostic versions are refuted at q = 3^k. The CN/permanent
  tool points to YES. B_5(19) is true.
- A NO proof must combine mod-p structure (C_p) with the 0/1 nonlinearity π_P ∈ {s, s+p}. That is the original
  problem, and the mod-r view adds no lever.

**ROUTE TO PROOF: no** (a judgement backed by three obstructions, not a refutation of (T)). r | p+1 information is
complete but every identity found is either weight-linear (blind beyond Λ), tautological on box solutions
(heuristically beyond the two moments), field-agnostic and so capped at q = 3^k, or, in its uniform r = 5 form,
already false at p = 19.

## 7. TRIED_LOG entry draft

### W28-p2-pplus1 — Nonlinear / mod-r invariants with r | p+1 (Rédei in F_{p²}, μ_{p+1} products, mod-r blocking B_r)
- **Wave / dir:** wave 28, `2026-12-12_wave28_p2_pplus1/` (program P2; untried item 12 combined with W26-coding-schur/R1)
- **Direction:** NO (lower bound) / barrier
- **Method & exact parameters:**
  - Formula F: R(u)^{p−1} = ∏_{L∋P} ζ_t(L)^{y_L} for imaginary u through P ∉ S, with ζ_t a bijection
    PG(1,p) → μ_{p+1}. Checked by `redei_fp2.py` (p = 5, 7, 11, 13; 205 random cases).
  - Prop A: every homomorphic (weight-linear) invariant, any group, is a function of y on Λ and holds on R1.
  - Prop B (r | p+1): AᵀA ≡ J − I, ker = ⟨1⟩, image {Σ ≡ 0}; T ↦ loads mod r injective for r ≥ 3 except that
    ∅ and the full plane share the zero load vector; B_r closed under complement. Checked by `check_modr.py`
    (p ≤ 19, all r | p+1).
  - Lemma M3′: p ≡ 2 mod 3 ⇒ some load ≡ 0 mod 3.
  - Barrier (a): q = 3^k cap-4 sets satisfy B_r for a prime r ≥ 5 dividing 3^k+1 (`unital9.py`).
  - Barrier (b): Alon permanent lemma (r prime), B_r false ⇒ per(A) ≡ 0 mod r. Ryser `permmod.c` at q = 2, 3, 5
    (per = 24, 3852, 4598378639550).
  - SA `sa_modr.c` for B_r and cap-c, p = 7..199, 20–60 s each.
- **Outcome:**
  - Solid: Formula F; Prop A; Prop B (partly known: W3-supersat4 O3, W12-radon P3, W13-galois, W26-coding-schur);
    M3′ (B_3(p) false for p ≡ 2 mod 3, c ≥ 3 only); per(A_{PG(2,p)}) ≡ 0 mod 3 for p ≡ 2 mod 3 (checked q = 2, 5;
    necessary but not sufficient: per ≡ 0 mod 3 at q = 3 although 209 sets have no load ≡ 0 mod 3); Fermat
    congruences mod prime r > C tautological on boxes (the "no contradiction beyond two moments" part is heuristic;
    same as W26-arith-momentLP).
  - Barrier (a) = W24 field-agnostic barrier (W1-A06 T3, W3-supersat4 O1) specialised to mod r. Barrier (c) is
    heuristic (no tool known).
  - Verified witnesses: B_4(7), B_4(11), **B_5(19)**, so no mod-5 argument proves c(19) ≥ 5; B_5(19) refutes only
    the uniform version (B_5(p) false for all p ≡ 4 mod 5), not (T).
  - SA failures at p ≥ 23 are not evidence (weak SA); an independent tabu search also fails on B_4(23) (best 14)
    and B_5(29) (best 13). The r ≥ 5 evidence is p = 19 only. B_5(29) is open; if false, c(29) = 5.
  - Novelty: Formula F, Prop A for μ_{p+1}, the mod-3 permanent corollary, the B_5(19) witness and the explicit
    mod-r injectivity/complement statements are not found in the repo; the rest of Prop B is in the repo (above);
    the permanent lemma is Alon 1999; M3′ is folklore level.
- **Why it stopped:** barrier (judgement backed by three obstructions, not a refutation of (T)). Weight-linear
  μ_{p+1} invariants are blind beyond Λ. Mod-r data are complete, but identities stop at r = 3. Field-agnostic forms
  are capped at q = 3^k (existing barrier). B_5 is true at p = 19, killing the uniform r = 5 version.
- **Untried variants:**
  - mod-r with several forbidden residues per line combined with C_p (no tool known);
  - per(A_{PG(2,p)}) mod r for r | p+1 at p = 7 (57×57, out of reach by Ryser; can only kill, never support);
  - B_5(29) with a stronger search (if false, c(29) = 5);
  - B_r SA restricted to density ≤ 4/p (blocking regime) at p = 23..59, to see whether B_r is weaker than cap-(r−1)
    also in that regime.
  - Probability of reaching #1159 via this line: ≤ 1 %.
