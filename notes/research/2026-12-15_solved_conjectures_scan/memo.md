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

## Full catalogue sweep (all 560 result folders, plus research branch and tooling)

**Method.** Every folder of `results/` was scored on the concatenation of its Markdown files with weighted
keywords (projective, finite field, blocking, transversal, hitting, Property B, discrepancy, character sum, Weil,
polynomial method, Nullstellensatz, Rédei, Singer, difference set, conic, linear hypergraph/space, design, incidence,
Kakeya, container, nibble, local lemma, LRAT/DRAT, certificate, collinear, secant, Desargues, spread, subplane,
unital, Baer, sum-product, Gauss sum). The README of each of the 70 highest-scoring folders was read; then exact
greps over all folders for Singer, Bose(–Chowla), "projective plane of order", Jamison, Brouwer, Nullstellensatz,
Rédei, Stepanov, hypergraph container, "blocking set". Scores (top 70): 139 erdos-block-size-multiplicity; 125 bec-matched-triangle-factors; 92 erdos-85-four-cycle-threshold; 89 yan-peng-linear-perfection; 88 erdos-bounded-blocking-set; 86 erdos-general-position-pinned-distances; 82 erdos-1192-quadratic-energy; 79 dobbertin-exclude-multiplicities; 76 asgarli-ghioca-yip-blocking-pencil; 72 bermond-thomassen-digons; 71 ruzsa-slow-bases; 71 niho-four-values; 70 caiolo-ferroni-hoster; 69 chvatal-toughness; 67 bollobas-erdos-tuza-maximum-sets; 65 erdos-757-sidon-subsets; 63 erdos-hammer-838; 63 erdos-gyarfas-abelian-covers; 62 erdos-104-unit-circles; 62 blazsik-lemons-one-intersection; 61 de-verclos-projective-rigidity; 60 erdos-810-typical-latin; 57 johansen-helleseth-kholosha; 57 erdos-934-line-diameter; 55 multicolor-steiner-sail; 54 fox-sudakov-eight-cycles; 53 three-space-chromatic; 53 steinke-zakynthinou-agnostic-vc; 53 erdos-153-sidon-gaps; 52 ruzsa-periodic-attainment; 49 erdos-purdy-simplex-volumes; 49 erdos-132-rare-distances; 49 erdos-1011; 48 ryser-latin-square; 47 erdos-124-powers; 46 off-diagonal-ramsey-order; 46 hegarty-essential-subsets; 46 gyarfas-planar-degree-repetition; 46 erdos-66-logarithmic-bases; 46 erdos-611-clique-transversals; 46 behzad-vizing-total-coloring; 45 rainbow-seven-cycle; 44 terwilliger-graph-finiteness; 44 steinerberger-greedy-fourier; 44 erdos-1194-perfect-differences; 42 tyomkyn-uzzell-tradeoff; 42 komjath-property-b; 42 abelian-planar-difference-sets; 41 simplex-sphere-cover; 41 gyarfas-nearly-bipartite; 41 green-12-abelian-mobius-ladder; 41 botsford-cycle-spectra; 40 steiner-triple-system-sail; 40 rota-flag-block-tilings; 40 kitaev-word-representation; 39 pomerance-sarkozy-fluctuations; 39 jalan-moshkovitz-abelian-bias; 39 ge-le-essential-components; 38 duke-erdos-rodl-ten-cycles; 37 quadratic-triplicate-functions; 37 erdos-854-primorial-gaps; 36 wild-number-complete-graphs; 36 turan-growing-facets; 36 erdos-local-transversals; 36 erdos-727-governor-pairs; 36 erdos-1158-affine-boxes; 35 erdos-509-disk-covering; 35 erdos-357-distinct-consecutive-sums; 35 abss-triangle-free-packing; 34 packing-bounded-codegree; 

**Verdicts on the folders that touch planes, lines or transversals** (beyond L1–L4 above):
| folder | what it is | relevance to #1159 |
|---|---|---|
| erdos-1192-quadratic-energy | Bose–Chowla / projective Singer sets B: about (log q)^{1/r} translates of ±B are needed to make an order-r basis; bounded unions miss a positive proportion (simultaneous splitting of interpolating polynomials) | same log-from-splitting mechanism as AGY Thm 1.3 / Entin monodromy and our Lemma U (wave 30); for unions of translates of a Singer set, i.e. of lines, a known phenomenon here; context |
| niho-four-values | Walsh spectra of Niho power maps over F_{2^{2m}} | none |
| erdos-85-four-cycle-threshold | C4-free graphs from the affine polarity over F_q, q = 2^m | none (graph extremal) |
| gyarfas-planar-degree-repetition | rational point sets with repeated point degrees at most twice | none |
| yan-peng-linear-perfection | Lagrangian density of linear r-graphs | none |
| erdos-934-line-diameter, moore-fixed-radius | uses projective-plane incidence graphs as extremal examples | none |
| blazsik-lemons-one-intersection | weak k-colourings when edges have no one-point intersections | opposite regime (lines meet in exactly one point) |
| steiner-triple-system-sail, multicolor-steiner-sail | Ramsey for sails in Steiner triple systems | none |
| erdos-local-transversals | Erdős–Hajnal–Tuza local transversal numbers | none (transversal number, not bounded multiplicity) |
| erdos-general-position-pinned-distances | pinned distances in general position, uses a Nullstellensatz step | none |
| rainbow-seven-cycle | "blocking set" in the graph-path sense | none |
| komjath-property-b, erdos-901-property-b | Property B (L1, L2) | screened above |
No folder states anything about c(PG(2,p)), prime planes and bounded secants, PG(2,13), or the C = 4 window.

**Tooling worth reusing.**
- `integrations/prove2me/Definitions/Def_Prove2MeErdosBlockingTranslationPlanes.lean` (Lean 4.33.1, Mathlib
  0df444a…; mission definitions from Prove2Me): points of a translation plane from a spread S of K^{2e}, projective
  lines, the line at infinity, and the goal "∃ B, 1 ≤ |B ∩ ℓ| ≤ bound for every line". With e = 1, K = F_13 and S
  the 14 one-dimensional subspaces of F_13², this is PG(2,13). So **both halves of c(PG(2,13)) = 5 can be stated
  verbatim in an existing, externally used formal framework**: upper bound ∃ B with 1 ≤ |B ∩ ℓ| ≤ 5 (finite check of
  the 29-point set), lower bound ∀ B ∃ ℓ with |B ∩ ℓ| ∉ [1,4]. The mission proofs keep their Apache-2.0 licence
  (`integrations/mission-proofs/LICENSE`); the collection itself is MIT.
- Certificate pattern of their large finite proofs (`scripts/generate_eight_plane_certificates.py`,
  `generate_five_runner_certificates.py`, docs/formalization.md): an untrusted producer writes explicit
  certificates; a Lean checker proves coverage of the case split and soundness of each cut, and packed tables are
  checked with `decide +kernel`. This is the architecture route C would need in Lean (coverage of the 37 → 24 → 797,940
  case tree in Lean, each item an LRAT or Farkas certificate checked by a verified checker). Not attempted; size
  is the obstacle (575,148 LRAT items).
- `integrations/mission-proofs/check_external_proofs.py`: imports a proof into a fresh file, applies the exported
  theorem to the mission type, lists axioms and runs `leanchecker`; a template for an independent check of any
  future Lean file here.

**For the other repositories.** #901: their results are asymptotic (n large, o(1) terms) and say nothing for n = 6 or
the 147-edge threshold. Doche–Mendès France: the only Rudin–Shapiro occurrence (erdos-177-discrepancy) is a
discrepancy example, unrelated. Kimberling / OEIS conjectures: no overlap found.
