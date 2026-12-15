# Scan of 1337isnot1337/solved-conjectures for #1159 (2026-12-15)

Source: https://github.com/1337isnot1337/solved-conjectures, `main` at commit 7ab4f7d (MIT licence; proofs must be
credited as the repository asks: authors of the original problem, the specific proof file, itsdavis.com).
About 560 result folders. Review status below is as stated by each page; most are unrefereed, several only
internally reviewed. Nothing here is used as a proof in this repository until it has been read in full here.

Keyword scan of `results/` (folders containing the term): "projective plane" 18, "blocking" 24, "Property B" 15,
"transversal" 57, "hitting set" 5, "character sum" 18, "container" 8, "two-coloring" 27, "difference set" 25,
"Singer" 5, "Rédei" 1, "PG(2" 0. Every folder in the "projective plane", "blocking" and "Property B" lists was
opened at README level; the six below were read further.

## Already in PRIOR_ART.md (no change)
- `results/erdos-bounded-blocking-set` — bounded caps for translation planes with kernel of bounded
  characteristic; "The absolute bound for all finite projective planes remains open"; independent review pending;
  external Lean proof by Jaaaayden (`Jaaaayden/erdos-lean-proofs`, `Prove2MeErdosBlockingTranslationPlanes`).
  Does not cover prime q.
- `results/asgarli-ghioca-yip-blocking-pencil` — AGY Question 5.4 (Θ_d(log q)), Lean-verified pencil theorem;
  `REFLEXIVE.md`: effective AGY Thm 1.3 for unions of reflexive curves of bounded degree. Pre-empted lead C01
  (2026-12-10 entry).

## New leads (not yet tried here; check TRIED_LOG before any run)

**L1. Deletion core + random-order colouring (`results/erdos-901-property-b/CODEGREES.md`, 12 Dec 2026, no
independent review, no Lean).** Statement: an n-uniform family without Property B with at most 2^n n^α edges
contains a subfamily J with ≥ 2^n/(1024 n^a) edges (a = 1/(2−β)) in which ⌊βn⌋ vertices of each edge can be chosen
so that every ⌊cn/log₂n⌋ of them lie together in ≥ 2^{(1−β−c(α+a)−o(1))n} edges of J. Method: delete edges lacking
the internal codegrees; colour vertices with high conditional loads; charge each witness at the step revealing its
last vertex; finish by a random ordering (Cherkashin–Kozik, arXiv:1310.1368) and the local lemma.
Why it matters: it is a proved "few objects ⇒ structured core" step, the shape of the missing inverse step S\*
("bounded loads ⇒ intermediate-scale structure", wave 33 synthesis). Transfer question: replace "edges of a family
without Property B" by "lines carrying the load of S", and Property B by "S meets every line". Neither Cherkashin–Kozik
nor the deletion-core charging argument appears in this repository yet (checked 2026-12-15).

**L2. Deletion core for infinite Property B (`results/komjath-property-b`).** Repeatedly discard an edge when every
infinite subset contains a finite pattern occurring in at most countably many remaining edges; the family is
2-colourable iff the surviving core is. Same deletion-core idea as L1, infinite setting; context for L1 only.

**L3. Line-size distributions of point sets in PG(2,p), p prime (`results/erdos-block-size-multiplicity`,
Erdős–Purdy / Erdős #734; independent review pending).**
- `prime-planes.md`: every noncollinear v-set in PG(2,p) spans ≫ v^{5/7} lines of one size, via the pair count
  b ≪ v^{2/3}M^{2/3} and Stevens–de Zeeuw (arXiv:1609.06284, Cor. 14, range v ≪ p^{7/6}). A (1..C)-set has
  v ≍ p, inside that range. Stevens–de Zeeuw is already used here (wave 30 `incidence`); what is new is the
  "concentration in an arbitrary finite plane" lemma at the end of that file (random-line count X, (q+1)² = N + q),
  worth comparing with the load moments of the C = 4 window.
- `quadratic-subsets.md`: for P ⊆ F² of density ≥ α and boundedly many quadratic layers, one layer recovers all but
  O(q) of its intersections as whole blocks (large characteristic). A stability statement for point sets aligned
  with conic families; compare with the conic constructions (Illés–Szőnyi–Wettl, AGY Thm 5.1) and wave 60 (torus).
- `field-obstruction.md`: power gap M ≫ v^{1/2+ε} for point sets in a plane over any field.

**L4. Multipliers of abelian planar difference sets (`results/abelian-planar-difference-sets`, second internal
review 15 Dec 2026).** Fixed subplanes of scalar multipliers of order three, Sylow-3 restrictions. Low relevance:
background for the Singer-invariant sets of the current wave strategy only.

## Formalisation (plan, nothing done)
Their Lean package (`lean/`, toolchain leanprover/lean4:v4.35.0, Mathlib; `AsgarliGhiocaYip*.lean`: projective lines
over a finite field) and Jaaaayden's translation-plane proof already define projective planes, lines and blocking
sets. With these definitions:
1. state c(PG(2,13)) = 5 in Lean;
2. prove c(PG(2,13)) ≤ 5 by evaluation: the 29-point set of `paper/pg13` meets each of the 183 lines in 1–5 points
   (finite check, `decide` / `native_decide`, disclose which);
3. the lower bound (575,148 LRAT items) is out of reach for now; record it as the open part.
Reusing their code requires keeping the MIT notice and crediting the files used.

## Not found
No folder states anything about c(PG(2,p)) for primes p, about PG(2,13), or about the C = 4 window.

## Deeper pass (same day): research branch, full read of L1 and L3, screening

Also read: their `research` branch (fetched 2026-12-15): `research/erdos-bounded-blocking-set/{README,TWISTS,ANDRE}.md`
and `research/erdos-901-property-b/README.md` (earlier weighted-intersection-tail theorem); `results/
erdos-901-property-b/CODEGREES.md` §§0–2 in full; `results/erdos-block-size-multiplicity/prime-planes.md` in full.

**New prior art (YES direction, non-Desarguesian planes; not in PRIOR_ART.md before today):**
- `TWISTS.md`: spreads with at most m semilinear exponents (x ↦ A x^{[t]}, t ∈ T, |T| = m) over F_{p^n}: a set
  meeting every line between 1 and 1 + max(p^{es}, m R_s p^s) times, s = e·lcm(1..m), R_s = (p^{s+1}−1)/(p−1);
  uniform in n, the spread and the exponents, for bounded p, e, m.
- `ANDRE.md`: for André presentations, a criterion (quantity γ from the norm assignment on the base field) for when
  boundedly many translated Frobenius graphs can carry such a set; a statement about this construction only.
- Both cite **Heinz1729, *Cross-repair*, Appendix D, Theorems 1–2** (`Heinz1729/erdos1159-shallow-blocking`,
  archive/milestones/cross/Cross-repair.html): André planes over a fixed base field of size q ≥ 3 have such a set
  with cap q + 1 for all assignments (two graphs and one point at infinity). Fixed characteristic throughout; no
  statement for prime order. Consistent with the Zenodo deposit of Yi Yu (watch list).

**Screen of L1 (deletion core + adaptive exposure): does not transfer. Verdict KILLED as a route.**
1. The 901 theorem lives in the regime |H| ≤ 2^n n^α with edges of size n; the line system of PG(2,q) has
   q² + q + 1 ≈ n² edges of size n = q + 1, a different regime by an exponential factor.
2. Its conclusion is a core with high internal codegrees. The line system is linear: two points lie on exactly one
   line, so every t-set with t ≥ 2 has codegree ≤ 1. A "no structured core ⇒ good object exists" transfer would
   therefore say every linear system of this size has a (1..C)-transversal. That is false: Alon's random sub-line
   systems (#664) and Nie arXiv:2609.07736 are linear and need Θ(log) caps. So low codegree cannot be the
   discriminating structure for #1159, and the obstruction must use more than codegrees (it must see the plane).
3. Used constructively (the load-driven exposure as a way to build S), it is a random/adaptive method and meets the
   recorded e·ln q barrier (TRIED_LOG W1-B05-nibble; Lovett–Meka entry, wave 33 synthesis).
Kept as context only. No run needed.

**Screen of L3 (line-size distributions): redundant.** The concentration lemma in `prime-planes.md` is the exact
second moment of a random line, already the basis of the C = 4 moment window. Its sharper part uses Lewko,
arXiv:2609.27023, Theorem 1, already analysed here (BARRIERS_INDEX row 29 and wave 30 `lit_typeset`: upper-direction
bound on rich lines; beats the second moment only for k ≳ 30|S|/p). The quadratic-layer stability theorem
(`quadratic-subsets.md`) needs point sets of density ≥ α in F_q² and large characteristic; a (1..C)-set has density
≍ C/q, outside its range. No run needed.

**What remains useful:** the formalisation plan above, the new prior-art rows, and the publication point: this project
works continuously on blocking-set questions in fixed characteristic.
