# Wave 25 (non-Desarguesian planes): adversarial review

Date: 2026-12-12. Reviewer code and logs: local scratch (not committed).
Everything below was recomputed with code written for this review. The only things reused from the memo directory are:
- the line lists produced by `planes.build` (dumped to arrays, then checked from scratch);
- `planes.GF(2,4)` as a multiplication table, to write down the maps (a x², b y²) in Hall(16)'s coordinates. Every resulting map was then checked to send lines to lines.

## Verdict

**GO for committing, after the four text fixes in §5.**
- Every result that matters holds up:
  - all 22 planes satisfy the axioms;
  - all 14 claimed non-Desarguesian planes really are non-Desarguesian;
  - all 21 witnesses are valid;
  - GTF(27) and GTF(243) reach c = 4 when rebuilt from scratch;
  - all 45 Hall(16) INFEASIBLE verdicts are reproduced and are now DRAT-certified.
- One table entry is wrong: GTF27 and GTF64 do not have "2 / 2" translation lines and points.
- There are two overclaims in the wording.

## 1. Planes: axioms and non-Desarguesian status

**Axioms.** Checked for all 22 planes, PG/GTF 81 and 243 included. The check:
- N = q²+q+1 lines of size q+1, all distinct;
- every point on exactly q+1 lines;
- for every point P, the lines through P cover every other point exactly once.

This is exact for every order, so the spread-check substitute was not needed. Result: **CONFIRMED, 22/22.**

**Non-Desarguesian status.** My method is different from the memo's random Desargues configurations:
- I build the Hall coordinatisation, i.e. the planar ternary ring T(x,m,b), from a quadrangle.
- I test linearity, associativity of + and ·, and both distributive laws exhaustively (q³ triples).
- A plane is Desarguesian iff this ring is a field. So a single failure is a proof that the plane is not Desarguesian.
- Three quadrangles per plane were used, the first with the memo's line at infinity.

Results:
- All 8 PG planes come out as fields.
- HALL9/16/25, DHALL9/16/25, HUGHES9, SF16, SFB16, GTF27/64/81/243 and KNUTH32 all fail. Multiplication is non-associative in every case.
- **CONFIRMED, 14/14 non-Desarguesian, and the 8 PG are Desarguesian.**

**Invariant: translation lines and points.** I computed these exactly with Hall's criterion: ℓ is a translation line iff the ring coordinatised with ℓ at infinity is a quasifield. Translation points were computed in the dual. Two quadrangles were used per line, and they always agreed.

| plane | memo | this review |
|---|---|---|
| PG9 / PG16 | all / all | 91/91, 273/273 (all lines and points tested) |
| HALL9, HALL16 | 1 / 0 | 1 / 0 (all tested) — CONFIRMED |
| DHALL9, DHALL16 | 0 / 1 | 0 / 1 (all tested) — CONFIRMED |
| HUGHES9 | 0 / 0 | 0 / 0 (all tested) — CONFIRMED. There are exactly 4 planes of order 9, so this identifies it as Hughes. |
| SF16, SFB16 | 1 / 1 | 1 / 1 (all tested) — CONFIRMED |
| HALL25, DHALL25 | 1/0, 0/1 (sample) | 1/0, 0/1 (all 651 tested) — CONFIRMED |
| KNUTH32 | 1 / 1 (sample) | 1 / 1 (all 1057 tested) — CONFIRMED |
| **GTF27** | **2 / 2 (sample)** | **1 / 1 (all 757 lines and 757 points tested) — REFUTED** |
| **GTF64** | **2 / 2 (sample)** | **1 / 1 (61 sampled, including the memo's line) — REFUTED** |

The theory gives the same answer: a non-Desarguesian translation plane has exactly one translation line. So "2" is impossible. The memo's sampled elation test (60 configurations per line) gives false positives on GTF27 and GTF64. This does not affect any value of c, but the table and `plane_checks.txt` need a note.

**Not checked:** whether SF16 and SFB16 are isomorphic. The memo already says so. Even so, the summary's phrase "two semifield planes" should read "two semifield presemifields (isomorphism not tested)".

## 2. Witnesses

My own load computation agrees with `check_witness.out` for all 21 files: every line has load at least 1, the stated maximum is reached, and the histograms are identical.

**CONFIRMED, 21/21.** The verified upper bounds:
- order 9: 4 for all four planes;
- order 16: 4 for PG16; 5 for HALL16, DHALL16, SF16 and SFB16;
- order 25: 5 for PG25, HALL25 and DHALL25;
- order 27: 4 for PG27 and GTF27;
- order 32: 5 for PG32 and KNUTH32;
- order 64: 5 for PG64 (6 also stored) and 6 for GTF64;
- order 243: 4 for PG243 and GTF243.

**c = 4 for GTF27 and GTF243, rebuilt from scratch.** I wrote my own GF(3^r) (my own primitive polynomial) and my own spread-to-plane code, and used x∘y = xy − c x³y⁹. The no-zero-divisor condition is exactly "c is a non-square", which I checked.
- **GTF27:** I used all 13 admissible c. Each plane passes the axioms and is non-Desarguesian. For each c, exactly **52** of the 19682 additive ℓ give a set with max load 4 (54 points). My PG27 also gives exactly 52. **CONFIRMED.**
  - ℓ = x + x⁹ works only for the memo's c in its coordinates. This depends on the coordinates and does not matter.
- **GTF243:** I used 4 admissible c (one of them c = 2), and every plane passes the axioms and is non-Desarguesian.
  - For two of them, ℓ = x⁹ gives max load 4 with 486 points.
  - For the other two, ℓ = x⁹ fails, but 22 of the 242 scalar multiples a·x⁹ work.
  - **CONFIRMED** (c(GTF243) = 4, with the moment bound).
- **r = 4 failure:** in my PG81 and GTF81, every a·x^e with e ∈ {3, 9, 27} leaves the missed lines non-concurrent, and a·x gives load 81. **CONFIRMED.** This was checked for monomials only, like the memo; it is not a proof that the ansatz fails for every ℓ.
- **Mechanism sketch** ("−1 is a non-square iff r is odd", kernel sizes 3 or 1): correct.

**Singer cosets in PG(2,16).** I rebuilt them with my own GF(2¹²) and trace difference set. Each of the 7 cosets of the order-39 subgroup is a 39-point cap-4 set of line type 1/2/4 with counts 117/39/117. **CONFIRMED.**

## 3. Lower-bound / UNSAT claims (Hall(16), 45 semilinear cyclic groups at cap 4)

**Re-run with a different encoding and solver.**
- The groups: I generated the maps (x,y) ↦ (a x², b y²) on HALL16 myself, kept those that send every line to a line, and deduplicated by orbit partition.
- This gives **45** groups, all of order 4 with 75 point orbits. The same procedure on PG16 gives **225**, matching the memo.
- The encoding:
  - one variable per point, made equivalent to its orbit variable;
  - for each line, an at-least-1 clause and a sequential-counter at-most-4.
- **MiniSat 2.2 (python-sat): 45/45 UNSAT.**
- Positive control: the first 12 PG16 groups are all SAT, and the decoded sets were checked to have loads in [1,4].

**Certificates.** All 45 CNFs were solved by CaDiCaL 3.1.0 with a DRAT proof. drat-trim gives **s VERIFIED for 45/45.**
- So the 45 verdicts are no longer "CP-SAT, no certificate". They are certified, for this encoding: no Hall(16) cap-4 set is a union of orbits of any of these 45 groups.
- **CONFIRMED (upgraded).** As the memo says, this excludes only sets invariant under these groups. c(Hall(16)) ∈ {4,5} stays open.

**Order 13.**
- |GL(4,4)| = 4⁶·255·63·15·3 has no factor 13, and |ΓL(4,4)| = 2·|GL(4,4)|.
- Hall(16) has a unique translation line (checked exactly above), so every collineation fixes it, and Aut = translations ⋊ complement with the complement ≤ ΓL(4,4) (kernel GF(4)).
- **CONFIRMED:** no collineation of order 13.

**Plain-SAT calibration** (CaDiCaL on PG16 at cap 4, about 930 s, no solution found): not re-run. **UNVERIFIED**, but it makes no positive claim.

**GTF64 "cap 5 not found, best 1 violated line orbit, |H| = 189":** the logs are in scratch only. **UNVERIFIED.** The memo correctly says this is not evidence.

## 4. Overclaims and wording

1. **Singer "exactly" — overclaim.**
   - The summary says "its cap-4 sets of 39 points are exactly the 7 cosets", and the French résumé says « les ensembles à cap 4 (39 points) sont exactement les classes ».
   - `singer16.py` only searches unions of Singer-subgroup cosets. It does not classify all 39-point cap-4 sets of PG(2,16).
   - Fix: "each of the 7 cosets of the order-39 Singer subgroup is a cap-4 set; no union of cosets of the subgroups of order 21 or 91 is". §2.1 of the memo is already worded correctly.
2. **"In characteristic 3, GTF planes match PG(2,3^r) exactly" — overclaim.**
   - This is in the summary, and in the résumé as « la famille GTF se comporte exactement comme PG(2,3^r) ».
   - Only r = 3 and r = 5 are shown, and c(GTF81) is undetermined.
   - Fix: "for r = 3 and 5".
3. **« deux plans non arguésiens nouveaux »** reads as if the planes were new. They are classical (Albert 1961). Fix: "deux valeurs de c, non trouvées dans les sources lues". The novelty of c(GTF27) = c(GTF243) = 4 itself is **UNVERIFIED**: no literature search was done beyond the sources the memo lists.
4. **"two semifield planes of order 16"**: they may be one plane. See §1.

**Housekeeping:**
- `SHA256SUMS` verifies (34 entries, all OK).
- The memo directory contains a `__pycache__/` directory, which must not be committed.
- `SHA256SUMS` will need regenerating after the text fixes, and should include this review.

## 5. Required before commit

1. Correct the GTF27 and GTF64 translation-line/point entries to 1 / 1 in memo §1 and `plane_checks.txt`, with a note that the sampled elation test gives false positives.
2. Remove "exactly" in the Singer sentence (summary and résumé).
3. Restrict "GTF matches PG in characteristic 3" to r = 3 and 5.
4. Delete `__pycache__/` and regenerate `SHA256SUMS`.

Optional: cite this review for the DRAT certification of the 45 Hall(16) group instances.

## Per-claim table

| claim | verdict |
|---|---|
| 22 planes satisfy the axioms | CONFIRMED (exact, all orders) |
| 14 planes non-Desarguesian, 8 PG Desarguesian | CONFIRMED (exhaustive ternary-ring test) |
| Hall / dual Hall / Hughes separated by translation counts | CONFIRMED (exact) |
| GTF27, GTF64 have 2 / 2 translation lines / points | REFUTED (exactly 1 / 1) |
| SF16 ≇ SFB16 | UNVERIFIED (not claimed by the memo) |
| 21 witnesses valid | CONFIRMED |
| c(GTF27) = 4 | CONFIRMED (independent rebuild, all 13 c) |
| c(GTF243) = 4 | CONFIRMED (independent rebuild, 4 c) |
| 52 working ℓ in PG27 and in GTF27 | CONFIRMED |
| two-graph ansatz fails for r = 4 (monomial ℓ) | CONFIRMED (monomials and their scalar multiples only) |
| 7 Singer cosets of order 39 are cap-4 in PG(2,16) | CONFIRMED |
| these are *all* the 39-point cap-4 sets | REFUTED as stated (not shown; overclaim) |
| 225 / 45 semilinear groups of order 4 (PG16 / Hall16) | CONFIRMED |
| 45 Hall(16) group models INFEASIBLE at cap 4 | CONFIRMED (MiniSat, plus CaDiCaL with DRAT verified, 45/45) |
| Hall(16) has no collineation of order 13 | CONFIRMED |
| c(Hall(16)) ∈ {4,5}; c(Hall(25)) ≤ 5 | CONFIRMED (status correctly stated as open) |
| GTF64 search details; plain CaDiCaL calibration | UNVERIFIED (scratch logs only; no positive claim) |
| "GTF matches PG exactly in char 3" | REFUTED as stated (only r = 3, 5) |
| values not in the sources read (novelty) | UNVERIFIED |
