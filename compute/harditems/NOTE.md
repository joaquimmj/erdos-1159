# Hard items of the all-t4 pencil split (9-29, 10-32, 11-34): what makes them cheaper (2026-12-08, exploration)

Status: **exploration, nothing dispatched, not evidence.** Branch `explore/harditems`. Measurements: this container,
4 cores, kissat 4.0.4 / CaDiCaL 3.1.0 / drat-trim (upstream HEAD, built as in `.github/workflows/compute.yml`).
Base item = the item of `../c929_all` (and its analogues for 10-32, 11-34): `gen826all.py 13 k s --p0type .. --l1 t
--l2 Z --p0 M --pencil ..`, P0 of the unique type, t ∈ {2,3,4} (R4), Z all 220 3-sets.

## 1. Files
- `gen826all.py`, `pencilreps826.py`: byte copies of `../c929_all` (reviewed there).
- `genh.py`: prints the gen826all.py CNF of an item and then modifies it, only by (a) appending clauses (symmetry
  breaking, splits) or (b) deleting clause groups of the base CNF (`--drop`, a relaxation). Options: `--clsvec` (§2),
  `--clsfr` (§2, weaker), `--drop pt` (§3), `--elz` (R8), `--lx m:Zm` (Zm split), `--size2` (R9), `--cls m:r`.
- `test_clsvec.py`: soundness of `--clsvec`, `--clsfr`, `--clsvec --drop pt` on real sets (§2.4).
- `la.c`: a small look-ahead cuber (own code) — see §5.
- `cuber.cpp`: CaDiCaL-library cuber — not usable (§5).

## 2. Frame-class lex-leader (`--clsvec`)
**2.1 Setting.** S a minimal cap-4 blocking set of PG(2,13) in case (k, s), P0 ∈ S with v4(P0) = k (type forced,
`../c929_all/NOTE.md` §1). A *frame* is F = (L0, L1, L2): L0 a tangent at P0, L1 ≠ L2 four-secants through P0. The
Möbius map g_F of the pencil at P0 with g_F(L0, L1, L2) = (∞, 0, 1) is the pencil action of the normalising
collineation of ENCODING.md §5 (steps 1, 2, 5; steps 3, 4, 6 fix every line through P0). The labeled pencil of F is
τ_F = τ ∘ g_F⁻¹ (τ(ℓ) = |ℓ ∩ S|); the canonical pencil is the lexmin τ_F over all frames (`pencilreps826.py`, the
reps of `reps.txt`). Let Φ(S, P0) be the set of frames whose τ_F is the canonical pencil.

**2.2 Class of a 4-secant.** For a 4-secant ℓ through P0 with S ∩ ℓ = {P0, A, B, C}: in coordinates with P0 at
infinity on ℓ (affine parameter z), cls(ℓ) is the orbit of (c − a)/(b − a) under the anharmonic group (the cross-ratio
class of the 4 points). It does not depend on the order of A, B, C nor on the coordinates (collineations fixing P0 and
ℓ act on ℓ as affine maps of z). Classes are ranked G (generic, {3,5,6,8,9,11}) = 0 < H ({2,7,12}) = 1 < E ({4,10}) = 2
(the order of `gen2.t_classes`, R4). In the normal form, cls(L1) = class of t (S ∩ L1 = {P0, (1,0,0), (1,0,1), (1,0,t)})
and cls(L2) = class of Z.

**2.3 Lemma (lex-leader).** For F ∈ Φ let v(F) = (cls(g_F⁻¹(μ)) : μ = 0, 1, then the slopes of M ascending), the class
vector of the 4-secants as they appear in the normal form of F. Choose F* ∈ Φ with v(F*) lexmin. Then S has a normal
form (with frame F*, then (Q1, R) by R4, then any tangent M1 at Q1, ENCODING.md §5 steps 3-6) in which the pencil is the
canonical rep, t ∈ {3, 2, 4}, and **v(id) ≤lex v(F) for every frame F of the normal-form pencil that maps it to itself**.
*Proof.* Steps 3-6 fix every line through P0 and do not change S as a set of lines through P0 with their classes,
so the pencil and the classes are those of F*. In normal-form coordinates the frames of Φ are exactly the frames F with
τ ∘ g_F⁻¹ = τ (τ the rep), i.e. `genh.frames(pencil)`, and for such F the vector v(F) is
(cls(line of slope g_F⁻¹(μ)))_μ (classes are invariants). v(id) = v(F*) is lexmin among them by the choice. ∎
R4 (choice of (Q1, R) on L1) is applied after F*: it changes neither L1 nor any class, so t ∈ reps as before.
The other freedom of the normal form (M1, R8) is untouched; `--elz` can be combined (not used: no gain, §4).
**Encoding.** For each 4-secant y = μx, μ ∈ M: three indicator variables c_{μ,r}, clauses
¬a ∨ ¬b ∨ ¬c ∨ c_{μ,cls(a,b,c)} for all 220 triples of {(1,μ,z) : z = 1..12} ((1,μ,0) ∈ M1 is not in S) and pairwise
¬c_{μ,r} ∨ ¬c_{μ,r'}; for μ = 0, 1 the indicators are the constants given by t and Z. Since S ∩ (y = μx) \ {P0} is
exactly one triple (line counter), exactly one indicator is true and it is the class. For each frame F ≠ id in
`frames(pencil)`, a chain e_0 = true, e_{j+1} ← e_j ∧ (A_j = B_j), and e_j ∧ A_j = r ∧ B_j = r' (r' < r) forbidden,
A = v(id), B = v(F): this is v(id) ≤lex v(F). In a real lex-leader normal form, setting every auxiliary variable to its
intended value satisfies all clauses, so the CNF keeps every such S (soundness); `--clsfr` is the first coordinate only.
**2.4 Test** (`python3 compute/harditems/test_clsvec.py`): on the 4 q = 7 test sets, q7_cap4 and Klein's q = 11 set,
for every P0 with v4 = k it enumerates all frames by its own linear algebra (`find_T`), computes the canonical pencil
and the lexmin class vector, and checks that every normal form of a lex-leader frame (all (Q1, R) with t ∈ reps, all
tangents M1) satisfies `genh.py ... --clsvec`, `--clsfr` and `--clsvec --drop pt`; normal forms of canonical-pencil
frames with a larger class vector are rejected by `--clsvec` (non-vacuity). Classes for p = 7, 11 come from the same
`t_classes(p)`.

## 3. Relaxation `--drop pt`
The per-point block of gen826all.py (for every point P a counter of the 4-secants through P, and x_P ⇒ v4(P) ≤ k for
P ≠ P0) is deleted; every other clause is kept verbatim (same variable numbering). The CNF is a sub-multiset of the
item CNF, so every model of the item CNF is a model of it: UNSAT of the relaxed CNF implies UNSAT of the item
(ENCODING.md §6 already drops per-point bounds this way). The pencil, the 4-secant count at P0 and the type of P0 stay.

## 4. Measurements
(see the tables below; filled in as runs finish)
