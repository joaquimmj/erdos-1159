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

## 4. Measurements (this container, 4 cores; most runs shared the machine with 4-6 jobs, so times are "under load")
**4.1 Proxy 8-26, item rep 1, t = 2, Z = {1,2,10}** (kissat -n, 4 jobs in parallel; 8-26 has the same s = 3k + 2 shape):
| variant | s | remark |
|---|---|---|
| base (c826_all item) | 57 (t=3: 60, t=4: 66) | |
| `--elz` (R8), Z of orbit rank 0 / 3 / 6 / 9 | 57 / 53 / 68 / 61 | no gain (base 57-71 for the same Z) |
| kissat `--unsat` / CaDiCaL | 48 / 62 | |
| `--tan 1` (minimality per point) / `--pcount` | 66 / 379 | redundant constraints hurt |
| split `--two z0` (12 leaves) | 5.0-6.4 per leaf, ≈ 70 total | no gain |
| split `--lx 5:Zm` (220 leaves) | 1.2 per leaf, ≈ 264 total | 4.6x worse |
| coarser item: 6 Z at once (`--l2min 8`) | 680 | vs ≈ 6 x 60: coarser is worse |
| `--drop pt` / `--drop size` / `--drop pt,size` | 30.6 / 62.6 / 36.2 | per-point block is dead weight |
| `--clsfr`: t=4 / t=2 | 7.6 / 22.3 | |
| `--clsvec`: t=4 / t=2 / t=3 | 6.7 / 27.0 / 60.4 | t=3 with Z of class G: no constraint bites |
| `--clsvec --drop pt`: t=2 / t=3 | 13.7 / 34.8 | |
| with proof + drat-trim: base / `--clsvec --drop pt` (t=2) | 55 + 67 = 122 / 12 + 16 = 28 | proof 65 MB / 24 MB |

**4.2 9-29** (base: `../probe_929_1032/MEASURE.md`, kissat 805-1,340 s + drat-trim 1,417-1,967 s per item):
| item | variant | solve | check | remark |
|---|---|---|---|---|
| rep 3, t=4, Z={1,2,10} | `--clsvec --drop pt`, mono | 25 | | 4 frames |
| rep 3, t=2, Z={1,2,10} | same | 272 | | |
| rep 3, t=3, Z={1,2,10} | same, mono | 1,066 | (lost in a restart; rerun) | |
| rep 3, t=3, Z={1,2,10} | same, CnC depth 8 (262 leaves, all VERIFIED, cover VERIFIED) | 556 | 757 | wall 1,317 |
| rep 4, t=3, Z={1,2,10} | `--drop pt`, mono | 912 | | trivial stabiliser |
| rep 4, t=3, Z={1,2,10} | same, 288 cubes, no proof | 606 (sum) | | max cube 273 |
| rep 1, t=3, Z={2,5,9} | `--clsvec --drop pt`, mono | 1,070 | | |
| idx 395 (rep 1, t=3, Z={5,8,9}) | run.sh (CnC): 322 leaves | 483 | 681 | |
| idx 1235 (rep 2, t=4, Z={3,11,12}) | run.sh: whole item | 0.01 | 0.09 | contradiction by propagation |

**4.3 11-34** (one pencil, 6 frames):
| item | variant | result |
|---|---|---|
| t=3, Z={1,2,3} | base (c929-style item) | no verdict in 3,959 s |
| t=4, Z={1,2,3} | `--clsvec --drop pt`, mono | UNSAT 123 s |
| t=4, Z={1,2,3} (idx 440) | run.sh CnC depth 3 (test) | 23 leaves VERIFIED, 232 s + 344 s check |
| t=2, Z={1,2,3} | `--clsvec --drop pt`, mono | no verdict in 4,094 s |
| t=2, Z={1,2,3} | same, CnC depth 8, CT 30 | 228 leaves VERIFIED (644 s + 963 s) when the container restarted, 301 queued |
| t=3, Z={1,2,3} | same, CnC depth 8, CT 30 | 195 leaves VERIFIED (915 s + 1,310 s), 481 queued (heavy re-cubing) |

**4.4 10-32**: base item (rep 1, t=2, Z={1,2,3}): no verdict in 2,617 s.

## 5. Cube-and-conquer (`la.c`, `cnc_item.sh`, `run_cnc.sh`, `accept_cnc.py`)
- `la.c` (own code, ≈ 120 lines): failed-literal look-ahead on the 183 point variables, score (1+n(v))(1+n(¬v)),
  depth-d complete decision tree; failed literals are emitted as their own (propagation-refuted) cube, so the leaves are
  always a complete tree. CaDiCaL's `generate_cubes`/`lookahead` were tried first (`cuber.cpp`): generate_cubes returns
  internal literals and lookahead ignores assumptions, so not used. march_cu (used in `../w_cnc8`) was not built here.
- `cnc_item.sh`: whole item first for MONO_T s (easy items: no cubes); else la depth DEPTH; each leaf = item CNF + unit
  clauses, kissat with proof (limit CT; on timeout the leaf is re-cubed with depth DEPTH2), drat-trim; finally the cover
  (negated leaves alone, `p cnf nv #leaves`) through kissat + drat-trim. ENCODING.md §13.1 (b) then gives UNSAT.
- `run_cnc.sh` (via `h929/run.sh`, `h1032/run.sh`, `h1134/run.sh`; MODE=mono runs `run_items.sh`, the c929 pattern):
  same index map as `../c929_all`, one ITEM line per item with verdict, leaf counts, cover verdict, times, the item CNF
  sha256/16 and the sha256/16 of the per-leaf log (written to $OUT for the artifact).
- `accept_cnc.py K S NREP <ITEM files> [--leaves DIR] [--rehash n]`: index map, verdicts, leaf-log digest, every leaf
  UNSAT + VERIFIED, an independent pure cover check (DPLL on the leaf cubes), CNF rehash of sampled items and leaves.
  Tested on the real run of 11-34 idx 440 (accepted for that item) and three tamperings (a leaf verdict, a deleted leaf,
  a deleted leaf with the digest recomputed: rejected by digest, digest, cover).
- Review (2026-12-09, workflow: 3 reviews + verdict) and fixes A1-A7: the CnC logic is sound, acceptance was not.
  Now: la parses DIMACS strictly and clamps the candidates to nv; cnc_item.sh parses la output strictly ("a 0" = the
  empty cube, any other malformed line: item OPEN), uses an explicit split flag, cubes the item after any whole-item
  result that is not UNSAT + VERIFIED, keeps a SAT leaf's model (verdict SAT), runs the cover under `timeout $CCC` and
  logs its sha256; run_cnc.sh deduplicates todo.txt, uses per-item `mktemp -d` dirs, always rebuilds la (binary hash
  in the header), checks the index map against `$D/items.sha` and `../allt4q/mkcaseq.py`, and PRINTS every leaf row
  (`LEAF idx <row>`) before the item's ITEM line, one block per item under flock (job logs are collectable, artifacts
  are not); ITEM lines now have 17 fields with the case and full sha256 hashes. `accept_cnc.py` reads only the old
  format (14-field ITEM lines + leaf files) and is not evidence for a closure; 9-29 is accepted by
  `../c929_cnc/accept929.py` (both c929_q and c929_cnc logs, full item and leaf rehash, `../c929_cnc/NOTE.md`).
- Second review (2026-12-09, two reviews of branch cncfix-929: sound, fixes for reproducibility and liveness): the test
  fixtures are committed (`.gitignore` exception); `accept_cnc.py` never prints ACCEPTED and always exits 1; cnc_item.sh
  re-cubes only a cube whose kissat run hit CT (timeout exit 124), records any other no-verdict run (crash, missing
  binary, out of memory) as `s NO VERDICT`, stops the item at the first leaf that is not UNSAT + VERIFIED, and honours
  DEADLINE (run_cnc.sh: start + HARD); run_cnc.sh checks the tools and keeps item stderr out of the blocks; la prints
  `a 0` for a CNF with an empty clause. `test_cnc_item.sh` fails at once without TOOLS and runs every item under a
  300-s timeout.
