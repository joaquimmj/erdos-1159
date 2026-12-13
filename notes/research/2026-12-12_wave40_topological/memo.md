# Wave 40 — Topological combinatorics lens: Z_p-index, Dold, Smith, Hom complexes (W40-topological)

Status: research memo, reviewed (review.md); barrier, not a route to proof: equivariant topology on the (1..C)-set CSP certifies only existence or balance, collapses to finite SAT certificates in the full-line encoding (sharpening W26-topo-homology (iii)), and uses primality only through C < p; review corrections applied ("free iff C < p" refuted, AG(2,5) / W31 Thm D attribution removed, Theorem 2.4 downgraded to an observation, scope of Lemma 3.1 / Theorem 3.2 restricted).

Question (#1159, NO direction): show that for p prime and bounded C, PG(2,p) has no
**(1..C)-set** S (1 ≤ |S ∩ L| ≤ C for every line L) once p is large, using an equivariant
topological argument in which primality enters as it does in topological Tverberg
(free Z_p-actions on representation spheres, Dold's theorem, Z_p-index).

Grep of TRIED_LOG for Borsuk, Dold, Tverberg, equivariant, configuration space: the only related
entry is W26-topo-homology (homology / Fadell–Husseini gap between the cap-C complex Δ_C and the
non-blocking complex N, YES direction, degree version refuted, equivariant version screened out).
This memo looks at the NO direction and at the three standard schemes:

- (T1) the **solution-space scheme**: a G-space built from the solutions;
- (T2) the **map scheme** (Lovász / Hom complexes): a solution induces a G-map X(plane) → Y_C;
- (T3) **continuous relaxations / test maps** (measures, ham-sandwich over lines).

Reproduce: `gcc -O2 -o enum enum.c; gcc -O2 -o cubechi cubechi.c` in `scripts/`. `python3 run_enum.py AG 5 4` writes `data/AG5_C4.bin` (the enumeration binaries are not kept; about 20 MB). Then `./cubechi ../data/AG5_C4.bin 25`.

Labels: **solid** = proved here (or standard, with a reference); **heuristic**; **refuted**; **data**.

Main result. A sharp obstruction: none of (T1)–(T3) can give a NO proof. The reasons are:
(T1) every invariant compatible with a free action is also satisfied by the empty complex;
(T2) two points span a line, so the plane-side Hom complexes are discrete;
(T3) the relaxations have a collineation-fixed point.
Primality enters only through freeness of p-group actions. Freeness follows from **C < p**
(one direction only: C < p ⇒ free; for C ≥ p freeness can fail but need not, e.g. PG(2,3), C = 3
is free), and C < p does not distinguish q = p from q = p^h. All it yields is the orbit-counting
congruences already in W31-modcount. [Corrected in review: the earlier "free iff C < p" is false.]

---

## 0. Notation

Π a projective plane of order n, point set P, line set ℒ. F_C = F_C(Π) = set of (1..C)-sets.
For q = p^h, T ≅ (Z_p)^{2h} is the group of translations of PG(2,q) with axis ℓ∞ (elations with
axis ℓ∞), |T| = q². Scripts are in `scripts/` and data in `data/`. Compute used: about 15 CPU-min,
1 core, nice 19.

---

## 1. Where primality could enter (the model case)

In topological Tverberg the configuration space (deleted join) carries a free S_r-action. The
target S(W_r^{⊕(d+1)}), with W_r the reduced regular representation, carries a **free** Z_r-action
iff r is prime: for composite r a proper subgroup fixes vectors. Dold's theorem (any non-trivial
finite G acting freely: no G-map from an n-connected space to a free G-complex of dimension ≤ n)
then finishes. For the plane, the analogous objects are:

* the p lines of a parallel class of AG(2,p). The translation (x, y) ↦ (x+1, y) permutes them
  cyclically, so the load vector of S on that class lies in Z^p with the regular Z_p-action;
* the p points of an affine line, cyclically shifted;
* Singer subgroups Z_r ⊂ Z_{q²+q+1}.

The question is which space plays the role of the n-connected source. Sections 2–4 test the three
candidates.

---

## 2. (T1) The solution complex

**Definition.** K_C := ⋃ { cube [A, B] ⊂ [0,1]^P : A ⊆ B, A, B ∈ F_C }. This is a cubical complex.
Let G = Aut(Π) (or any subgroup); G acts on K_C.

**Lemma 2.1 (convexity and models; solid).**
(a) F_C is convex in the Boolean lattice: A ⊆ X ⊆ B with A, B ∈ F_C implies X ∈ F_C. Indeed X ⊇ A
is blocking, and X ⊆ B has cap ≤ C.
(b) K_C ≃ Δ(F_C), the order complex.
(c) Δ(F_C) ≃ N_min, the simplicial complex whose vertices are the minimal (1..C)-sets (= minimal
blocking sets with cap ≤ C) and whose faces are the families whose union has cap ≤ C.
(d) Δ(F_C) ≃ N_max, the complex on the maximal elements whose faces are the families with
blocking intersection.

*Proof.* (b) The face poset of K_C is I(F) = {(A, B)} ordered by (A, B) ≤ (A′, B′) iff A′ ⊆ A and
B ⊆ B′. The map (A, B) ↦ A from I(F) to F^op is monotone. Its fibre over the down-set of A₀ is
{(A, B) : A ⊇ A₀}. This fibre retracts monotonically by (A, B) ↦ (A₀, B), since (A, B) ≤ (A₀, B),
onto {(A₀, B)}, which has the minimum (A₀, A₀). So every fibre is contractible, and Quillen's fibre
lemma gives Δ(I(F)) ≃ Δ(F). (c) The up-sets F_{≥m} (m minimal) cover F. An intersection
F_{≥m₁} ∩ … ∩ F_{≥m_k} is non-empty iff m₁ ∪ … ∪ m_k has cap ≤ C, and then it has a minimum, so it
is a cone. Björner's nerve theorem for covers of posets gives (c). (d) is the dual argument. ∎

**Lemma 2.2 (freeness of the translation group; solid).** Let Π = PG(2,q), q = p^h, C < p. Then
no non-trivial element of T fixes an element of F_C. Hence T acts freely on the cells of K_C and on
|K_C|, on the faces of N_min, and on F_C itself.

*Proof.* Let 1 ≠ g ∈ T with centre d ∈ ℓ∞; g has order p. Its orbits on AG(2,q) consist of p
points on an affine line through d. If gS = S and x ∈ S \ ℓ∞, then the orbit of x lies in S ∩ xd,
so the load is ≥ p > C. If S ⊆ ℓ∞, then blocking forces S = ℓ∞ (each affine line meets ℓ∞ only in
its own direction), so the load on ℓ∞ is q+1 > C. A g-invariant cell [A, B] has A g-invariant, and
a point fixed in |K_C| lies in an invariant open cell. ∎

Only the implication C < p ⇒ free holds. For C ≥ p freeness can fail (q = 2, 4, 8, 9, 16 have
invariant sets, §5) but need not: at PG(2,3), C = 3 (p = C) every non-trivial translation fixes
0 (1..3)-sets, so T acts freely (and 9 | χ = −234); at q = 27, C = 4 the group (Z_3)² has no
invariant set (solver verdict, no certificate). [Corrected in review: the earlier claim that C < p
is sharp, i.e. "free iff C < p", is refuted by PG(2,3), C = 3.]

**Corollary 2.3 (standard consequences; solid).** If C < p and F_C ≠ ∅:
1. q² | χ(K_C) (χ of a finite complex with a cellular free action is divisible by the group
   order). In particular χ(K_C) ≠ 1, so K_C is not acyclic over any field, and not contractible.
2. Smith theory: no finite p-group acts on an F_p-acyclic complex without a fixed point. So K_C is
   not F_p-acyclic (this is weaker than 1).
3. Dold: a free Z_p-complex of dimension D is not D-connected. So conn(N_min) ≤ dim N_min − 1, and
   ind_{Z_p}(K_C) ≤ dim K_C (immediate). The bound ind_{Z_p}(K_C) ≤ dim N_min also holds, but needs a
   Z_p-equivariant map K_C → N_min; the nerve equivalence of Lemma 2.1 can be made equivariant
   (the cover by up-sets F_{≥m} is permuted by G), which the first draft did not say.

**Observation 2.4 (emptiness principle; solid, tautological: Corollary 2.3 plus contraposition).** For C < p the following are equivalent for PG(2,q):
(i) F_C = ∅;
(ii) "if F_C ≠ ∅ then K_C is F_p-acyclic";
(iii) "if F_C ≠ ∅ then K_C is (dim N_min)-connected";
(iv) "if F_C ≠ ∅ then χ(K_C) ≢ 0 mod p".

*Proof.* (i) implies (ii)–(iv) vacuously. Conversely, each of (ii)–(iv) together with F_C ≠ ∅
contradicts Corollary 2.3. ∎

So a NO proof in scheme (T1) must establish a positive topological property of K_C when it is
non-empty, and that property is exactly as hard as NO. The empty complex is free and satisfies
every invariant forced by freeness (χ(∅) = 0, ind = −1). Hence (**heuristic / meta framing, not a
proved theorem**) invariants of K_C can certify only **existence**, never non-existence: a topological lower bound on K_C (non-zero index, homology)
proves F_C ≠ ∅, which is the W26-topo-homology direction. This is the same circular shape as
W31-directions.

**Data (solid computations; `scripts/enum.c`, `cubechi.c`, `nerve.py`, `smith_check.py`).**
χ(K_C) is computed by a zeta transform, χ = Σ_{B∈F}(−1)^{|B|} Σ_{A⊆B, A∈F}(−1)^{|A|}.
b₀ = components; Betti numbers come from N_min / N_max where small enough. The counts |F_C|
agree with W31-modcount (64, 468, 4330, 640, 370880).

| plane | C | p ≤ C? | \|F_C\| | #min | χ(K_C) | b₀ | homotopy / Betti | sets fixed by one non-trivial translation (all conjugate) |
|---|---|---|---|---|---|---|---|---|
| PG(2,2) | 3 | yes | 64 | 7 | 1 | 1 | contractible (P ∈ F) | 16 |
| PG(2,3) | 3 | yes (=) | 468 | 234 | −234 = −2·3²·13 | 1 | Betti (1, 235, 0) over F_2, F_3, F_5, F_7 (∨ 235 S¹) | 0 |
| PG(2,3) | 4 | yes | 4330 | 247 | 1 | 1 | contractible (P ∈ F) | 64 |
| PG(2,4) | 3 | yes | 640 | 640 | 640 | 640 | discrete (360 Baer + 280 unitals) | 32 |
| PG(2,4) | 4 | yes | 370 880 | 10 720 | 560 | 1 | — | 832; χ(K^g) = −48 ≡ 560 (mod 2) ✓ |
| AG(2,3) | 3 | yes | 172 | 54 | 1 | 1 | contractible | 1 |
| AG(2,4) | 3 | yes | 120 | 120 | 120 | 120 | discrete | 8 |
| **AG(2,5)** | **4** | **no (free)** | 2 522 200 | — | **6000 = 2⁴·3·5³** | **1** | connected, not acyclic | **0** |

All Smith congruences χ(K) ≡ χ(K^g) (mod p) hold; they hold automatically for any Z_p-action, so
this is a consistency check only (at p = 2 a parity check). In the free case AG(2,5), C = 4, K_C is
connected with χ = 6000 ≡ 0 (mod 125). Divisibility by |T| = p² is Lemma 2.2. The extra factor
(5³ | χ) is **unexplained data**: it is *not* W31-modcount Theorem D, which counts sets in PG(2,p)
(not χ of an AG(2,5) complex), is conditional on Fix(J3) = 0 and holds at C = 4 only for
p ≥ p_J(4) = 7 (at p = 5, J3 fixes 10 sets and v₅(N(5,4)) = 2); and it is not Sylow-5 freeness
either, since |F_4(AG(2,5))| = 2 522 200 ≡ 75 (mod 125). [Corrected in review: the first draft
said this "matches W31-modcount Theorem D".] The rows with p ≤ C are not covered by Lemma 2.2; the
PG(2,3), C = 3 row is free nonetheless (0 fixed sets). For PG(2,5), C = 4, the complex is too large here (31 points); the vertex-level
shadow is N(5,4) = 14 611 075 = 5²·17·31·1109 (W31), divisible by |T| = 25 as Lemma 2.2 predicts.
So in every case with C < p the solution complex, when non-empty, is a non-acyclic connected
complex. Nothing in it is "trying to be contractible".

---

## 3. (T2) The map scheme: Hom complexes collapse on linear spaces

Encode the plane as a relational structure: Π has one (n+1)-ary relation R_Π, the ordered tuples
listing the points of a line. The Boolean template T_C has domain {0,1} and relation
"weight ∈ [1, C]". Then (1..C)-sets are exactly the homomorphisms Π → T_C. Take a test structure
Γ of the same signature and G ≤ Aut(Γ). The multihomomorphism complex Hom(Γ, ·) (Lovász;
Krokhin–Opršal–Wrochna–Živný, arXiv:2003.11351) is functorial: f: Π → T_C induces a G-map
Hom(Γ, Π) → Hom(Γ, T_C). The obstruction is "no such G-map". This is the scheme behind Kneser /
Alon–Frankl–Lovász, where Z_p with p prime acts on the p-uniform edges.

**Lemma 3.1 (discreteness; solid, for the full-line encoding only).** Encoding: one (n+1)-ary
relation whose tuples are the *injective* enumerations of full lines. If n ≥ 2 and every vertex of Γ lies in a tuple of R_Γ, then
Hom(Γ, Π) is 0-dimensional: every multihomomorphism is a homomorphism. The same holds for AG(2,n)
with its n-ary affine-line relation, n ≥ 3.

*Proof.* Let X_v ∋ a ≠ b and let e be a tuple containing v. Fix choices at the other n
coordinates of e (n ≥ 2 points, which span a line L). Both completions are enumerations of L
sharing n points, so the remaining point is the same: a = b. ∎
*Scope (added in review).* With a lower-arity encoding, e.g. a ternary "collinear triple" relation,
the lemma is false: fixing 2 coordinates leaves q − 1 choices, so multihomomorphisms are
non-trivial and Hom(Γ, Π) is not discrete. That encoding cannot express the load constraint
directly and falls under untried variant (c) below; it is not covered by Lemma 3.1 or Theorem 3.2.
(Brute-force check at q = 2, 3, `scripts/check_lemma31.py`: 42, 312 and 252 homomorphisms, no
enlargeable coordinate.)

**Theorem 3.2 (collapse to sub-configuration certificates; solid, in the full-line encoding of
Lemma 3.1; precise form of W26-topo-homology (iii), "only finite-q certificates", a partial
repeat).** Write G_h for the stabiliser of
h ∈ Hom(Γ, Π). The pair (Γ, G) obstructs, i.e. there is no G-map Hom(Γ, Π) → Hom(Γ, T_C), iff
there is h with no G_h-invariant homomorphism Γ → T_C. In that case the finite configuration
Π_h = (h(V(Γ)), {h(e)}) admits no labelling with weight in [1, C] on each line h(e). Conversely,
every set M ⊆ ℒ of lines admitting no S with 1 ≤ |S ∩ L| ≤ C for all L ∈ M is such a certificate
(Γ = M, G = 1).

*Proof.* By Lemma 3.1 the source is a discrete G-set ⊔ G/G_h, and a G-map from G/H to Y exists iff
Y^H ≠ ∅. Fixed points of the cubical complex Hom(Γ, T_C) lie in invariant cells, and the vertex
"all free coordinates 0" of an invariant valid cell is an invariant homomorphism. Given a labelling
λ of Π_h, the map λ∘h is a G_h-invariant homomorphism. ∎

So with the full-line encoding the topological method is exactly the purely combinatorial (SAT)
certificate "a family of lines with no (1..C)-transversal". Topology adds nothing.

**Lemma 3.3 (certificates are large; solid, elementary).** A family M with |M| ≤ n+1 always admits
S with |S ∩ L| = 1 for all L ∈ M: each L ∈ M has ≥ n+1 − (|M|−1) ≥ 1 point on no other member, and
S takes one such point per line. So a certificate needs ≥ n+2 lines, and by W19 Lemma LE (all
≤ 6-literal local configurations extend) certificates are global. That certificates of every
bounded size fail is **heuristic** beyond LE's range.

**Other encodings.**
(a) Incidence-graph encoding: both halves of the neighbourhood complex of the point–line
incidence graph are homotopy equivalent to the Tits building of GL₃(q), a wedge of q³ circles
(Solomon–Tits; check: (q²+q+1)(q−1)+1 = q³). The plane side is therefore topologically
1-dimensional, and Lovász-type bounds from it are trivial (**solid**, classical).
(b) Contravariant scheme Hom(·, Γ′): upper bounds on ind Hom(Π, Γ′) that come from homomorphisms
B′ → Π reduce in the same way to "B′ ↛ T_C" (**heuristic** as a statement about all possible
upper-bound methods).
(c) Encodings with auxiliary counter variables (pp-constructions): KOWZ show that minion
homomorphisms are preserved, so the collapse is expected to persist (**heuristic**, not checked).

**Where Z_p freeness appears in (T2), and why it does not separate primes.** For Γ = one affine
q-tuple with the cyclic shift Z_q (q = p^h), a cell of Hom(Γ, T_C) invariant under the subgroup of
order d has weight divisible by d, so the action is free iff C < (smallest prime factor of q) = p (a correct "iff": it concerns the
template, not the plane; do not conflate it with the refuted plane-side "iff").
The same holds with the additive group (Z_p)^h of the line. Freeness therefore separates C < p from
C ≥ p and is identical for q = p and q = p^h. This is the topological shadow of the wave-33 fact
"additive structure forces a line with ≥ p points" (**solid**).

---

## 4. (T3) Continuous relaxations and test maps

**Proposition 4.1 (fixed point of every convex relaxation; solid).** The polytope
Q_C = {x ∈ [0,1]^P : 1 ≤ x(L) ≤ C ∀L} contains the constant vector x ≡ t for every
t ∈ [1/(n+1), min(1, C/(n+1))]. That vector is fixed by the full collineation group. Any
G-invariant convex (or merely G-contractible) relaxation therefore has a G-fixed point, so every
equivariant test map on it has a G-equivariant "solution", and no Borsuk–Ulam / Dold obstruction
exists. A relaxation that avoids this fixed point must encode integrality; for instance the cubes
all of whose vertices are 0/1-solutions give exactly K_C, which is §2.

**Proposition 4.2 (topology outputs balance, not imbalance; solid but irrelevant).** Let ℘ be a
parallel class of AG(2,p) and λ(S) ∈ Z^p the load vector of S on ℘. The map
v_S ↦ λ(S) − mean(λ(S)) extends affinely on chains to a Z_p-map Δ(F_C) → W_p. If Δ(F_C) were
(p−2)-connected, Dold would give a chain S₀ ⊂ … ⊂ S_k in F_C and convex weights with Σ t_i λ(S_i)
constant on ℘. That is an equipartition statement and contradicts nothing.

Generally, Borsuk–Ulam-type theorems are intermediate-value theorems: they produce configurations
that are balanced along a codimension-k condition. The NO statement asks for an extreme line (load
0 or > C) for every S. In the plane the only "extreme value" tools are the moment identities
(Σ x_L, Σ x_L²), which give c ≥ 4 and nothing more (BARRIERS_INDEX, wave 24) (**heuristic**
framing, consistent with all the above).

---

## 5. Prime versus prime power (q = 5, 7, 11, 25 versus 4, 8, 9, 16, 27)

Search for translation-invariant (1..C)-sets with CP-SAT (1 worker, every solution re-verified on
all lines and for invariance; `scripts/invariant_sets.py`, output in `data/invariant_sets.out`):

The rows q = 5, 7, 11, 25 follow directly from Lemma 2.2 (C < p); the solver runs are a
consistency check, not independent evidence.

| q | p | C | group | result |
|---|---|---|---|---|
| 5, 7, 11 | q | 4 | ⟨(x,y)↦(x+1,y)⟩ ≅ Z_p | INFEASIBLE (as Lemma 2.2 predicts) |
| 25 | 5 | 4 | Z_5 | INFEASIBLE (prime power, C < p: behaves like a prime) |
| 4 | 2 | 3 | Z_2 | invariant set, 7 points, loads {1,3} (a Baer subplane) |
| 4 | 2 | 4 | Z_2 | 9 points |
| 8 | 2 | 4, 5 | Z_2 | 18 and 19 points |
| 16 | 2 | 5 | Z_2 | 43 points |
| 9 | 3 | 4 | Z_3 and (Z_3)² | 13 points, loads {1,4}: the Baer subplane PG(2,3) |
| 27 | 3 | 4 | (Z_3)² = ⟨x+1, y+1⟩ | INFEASIBLE (solver verdict, no certificate) |
| 27 | 3 | 4 | Z_3 | UNKNOWN after 120 s + 480 s (no verdict; q = 27 has no Baer subplane) |

For p-groups of translations, C < p implies freeness (Lemma 2.2); for C ≥ p freeness can fail
(q = 4, 8, 9, 16) but need not (PG(2,3), C = 3; q = 27, C = 4 with (Z_3)², solver verdict). The
relevant condition is C < p, not q prime versus q a prime power. [Corrected in review: the first
draft stated a "C < p versus C ≥ p" dichotomy.] For q = 25 with C = 4 the translation group acts
freely, exactly as for primes. So every equivariant statement in §§2–3 that uses T (or any p-subgroup) holds verbatim in
PG(2,p^h) whenever C < p, and cannot use primality of q. (Whether c(PG(2,25)) ≤ 4 is open in the
repo; see TRIED_LOG W15-sq-cap4Q25 and W15-sq-witnesses.) Primality of q could enter only through a group
whose structure differs between q = p and q = p^h, for instance the Sylow subgroup U of PGL(3,p)
of order p³ (versus q³). But U does not act freely: its J3-type elements fix sets at some p
(W31-modcount, Fix(J3)). What survives is the congruence p³ | N(p,C) of W31 Theorem D, for p ≥ p_J(C) (C = 4: p ≥ 7), and
the q² | χ congruence of K_C is the same kind of orbit count. Singer subgroups Z_r act freely only when there is no
Z_r-invariant (1..C)-set, which depends on the arithmetic of p²+p+1 (wave 25b). Their congruences
are again orbit counts.

**Centre of the size window.** K_C is graded by |S|, and the free T-action preserves each size
layer. Every layer, i.e. the T-invariant subfamily F_C ∩ {|S| = k} (not a cubical subcomplex of K_C), is
again free (Lemma 2.2), so the emptiness principle (Observation 2.4) applies layer by layer, at the centre |S| ≈ 2p..Cp as well. The topology does not single out any
size.

---

## 6. Verdict and precise obstruction

**Obstruction (sharp; all parts solid except where marked).** For PG(2,q), q = p^h, C < p, the
existence of (1..C)-sets is not decided by equivariant topology, for four reasons:
1. (T1) Every invariant of the solution complex K_C that is forced by a free G-action (χ ≡ 0 mod
   |G|, Smith non-acyclicity, Dold connectivity bound, Z_p-index ≤ dim) is satisfied by ∅. The
   NO-ward lemma "non-empty ⇒ acyclic / highly connected" is equivalent to NO (Observation 2.4, a
   tautology) and
   fails in every computed free YES case (AG(2,5) at C = 4: connected, χ = 6000).
2. (T2) In the Hom-complex scheme with the full-line encoding the plane side is discrete because
   two points determine a line (Lemma 3.1); lower-arity (ternary collinearity) encodings are not
   covered. Equivariant obstructions are exactly finite sub-configuration SAT certificates
   (Theorem 3.2), which need ≥ q+2 lines (Lemma 3.3). Graph encodings see only the 1-dimensional
   Tits building.
3. (T3) Convex or contractible relaxations contain the collineation-fixed uniform weighting
   (Proposition 4.1); Borsuk–Ulam-type theorems output balanced configurations (Proposition 4.2).
4. Primality: freeness of p-group actions follows from C < p (one direction only; PG(2,3), C = 3
   is free although C = p), and C < p holds equally for q = p and q = p^h (q = 25 data). The only
   arithmetic output is orbit-counting congruences (q² | χ; p³ | N for p ≥ p_J(C), C = 4: p ≥ 7),
   already in W31-modcount and satisfied by N = 0. 5³ | χ(K_4(AG(2,5))) is unexplained data.

Novelty: Lemma 2.1, Corollary 2.3 and Theorem 3.2 are standard tools applied to this CSP. The
emptiness principle is a tautology (Observation 2.4). The collapse statement (Theorem 3.2) is the
precise form of W26-topo-homology (iii) ("only finite-q certificates"), so it is a partial repeat
of that entry; in this exact form it is not found in the repo or in the literature read (Matoušek,
*Using the Borsuk–Ulam theorem*; KOWZ arXiv:2003.11351). Both are probably folklore in substance.

**ROUTE TO PROOF: no.** Equivariant topology here proves only existence statements or balance
statements. Applied to this CSP it reduces either to orbit counting (which the empty family
satisfies) or to finite SAT certificates. Its use of primality (free Z_p-actions) depends only on
C < p, which PG(2,p^h) shares.

---

## 7. Untried variants (low priority)

* Encodings with counter variables / pp-interpretations: prove that the collapse of Theorem 3.2
  persists (KOWZ minion-homomorphism invariance). Cost: low (theory). Expected: collapse persists.
* Relative / filtered version: the inclusion K_C^{(size ≤ k)} ⊂ K_C, or the pair (Δ_C, N) of
  W26-topo-homology with the free T-action, for the YES direction only. Cost: medium. Barrier:
  W26 (Bruen skeleton), and it gives existence only.
* Z_p-equivariant obstruction theory on the map S ↦ (load vectors on all p+1 parallel classes)
  into the complement of an arrangement of "balanced" subspaces. This yields equipartition
  statements only (Proposition 4.2), so it is not a NO tool.

---

## TRIED_LOG entry draft

### W40-topological — Equivariant topology (Dold, Smith, Z_p-index, Hom/box complexes) for the NO direction
- **Wave / dir:** wave 40, `2026-12-12_wave40_topological/` (memo.md; review.md)
- **Direction:** NO (attempted), obstruction
- **Method & exact parameters:** three schemes. (T1) Solution complex K_C = union of cubes [A,B]
  of (1..C)-sets (convex family; K_C ≃ order complex ≃ nerve N_min of minimal sets); free
  T = (Z_p)^{2h} action for C < p (Lemma 2.2); Smith, Dold, χ congruences. (T2) Hom/multihomomorphism
  complexes (Lovász; KOWZ arXiv:2003.11351) for Π → T_C with Boolean template T_C (weight in
  [1,C]), test structures Γ with Z_p ⊂ Aut(Γ); incidence-graph encoding. (T3) Convex relaxations
  and test maps to W_p. Exhaustive enumeration (enum.c) and χ / b₀ by zeta transform (cubechi.c):
  PG(2,2..4) and AG(2,3..5) at C = 3, 4; Betti numbers of N_min over F_2, F_3, F_5, F_7 where small;
  Smith check χ(K) ≡ χ(K^g) mod p; CP-SAT search for translation-invariant (1..C)-sets at
  q = 4, 5, 7, 8, 9, 11, 16, 25, 27.
- **Outcome:**
  - SOLID but tautological emptiness principle (Obs. 2.4): for C < p, NO_C ⇔ "F_C ≠ ∅ ⇒ K_C
    F_p-acyclic" ⇔ "… dim-connected" ⇔ "… χ ≢ 0 mod p". Circular: ∅ satisfies every freeness invariant.
  - SOLID collapse (Lemma 3.1 / Thm 3.2), full-line (n+1)-ary injective encoding only: Hom(Γ, plane)
    is discrete (two points span a line), so equivariant obstructions = sub-configuration SAT
    certificates (≥ q+2 lines, Lemma 3.3). Precise form of W26-topo-homology (iii) (partial repeat).
    Ternary collinearity encodings are not discrete and are not covered.
    Incidence-graph encoding sees the building ≃ ∨_{q³} S¹.
  - SOLID: convex relaxations have the collineation-fixed uniform point.
  - SOLID: C < p ⇒ translation freeness, the same for q = p^h (INFEASIBLE at q = 5, 7, 11, 25 with
    C = 4, immediate from Lemma 2.2). The converse is FALSE: PG(2,3), C = 3 is free (0 fixed sets).
    Invariant sets exist at q = 4, 8, 16 (p = 2) and q = 9 (Baer PG(2,3), loads {1,4});
    q = 27: (Z_3)² INFEASIBLE (solver verdict, no certificate), Z_3 UNKNOWN after 600 s.
  - Data: χ(K_C) = −234 (PG(2,3), C = 3; ∨ 235 S¹), 640 / 560 (PG(2,4), C = 3 / 4),
    6000 = 2⁴·3·5³ (AG(2,5), C = 4, connected, free); all Smith congruences hold (automatic). 5³ | χ
    in the free case is unexplained data: not W31 Thm D (which needs p ≥ p_J(C), C = 4: p ≥ 7, and
    v₅(N(5,4)) = 2), not Sylow freeness (|F| ≡ 75 mod 125).
- **Why it stopped:** barrier. Topology certifies only existence or balance; for this CSP it reduces
  to orbit counting (satisfied by N = 0) or to finite SAT certificates, and its use of primality
  depends only on C < p.
- **Untried variants:** pp-encodings with counter variables (expected to collapse too); filtered or
  relative complexes for the YES direction only.
