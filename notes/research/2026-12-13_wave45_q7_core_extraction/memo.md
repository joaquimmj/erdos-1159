# Wave 45: cutting-planes certificates and minimal unsat cores for the q = 7 pencil instances U2, U3, B0

Status: research memo, reviewed (review.md); certificates solid (U2, U3, B0 UNSAT at q = 7), but "3 pencil lower bounds suffice" is FALSE (normalisation artefact; unnormalised needs ≥ 4) and the necessary-row result is all 98 off-pencil rows by symmetry; no route to proof. Required edits R1–R6 applied.

Direction: NO (lower bound), restricted shapes. This memo runs the untried
variant of W43-cp-certified-mining: "Produce VeriPB certificates for the q = 7 pencil instances U2/U3 (W34-c1 B0, W38,
W43-pencil-variance-ladder) and extract minimal unsat cores over line constraints". It also touches the W19 variant
"mining UNSAT cores over line groups for GLOBAL objects". It does not mine the derived cuts or rows of the cutting-planes
proofs; that was W43's global-row mining.

Labels: **solid** means a proof, or a computation whose positive answers come with independently re-checked models and
whose negative answers come with checked certificates. **numerical** means solver output without a certificate.
**heuristic** means a plausible reading. **refuted** means shown false.
Novelty phrase used: "not found in the repo / literature read".

Compute: about 40 CPU-minutes, one core, nice 19. About 12 of those minutes went to two runs without symmetry breaking,
which were stopped; see §6.

## 0. Summary

1. **Certificates (solid).** At q = 7, the three shapes U3, U2 and B0 are UNSAT. Each one comes with:
   - a cutting-planes proof from RoundingSat, checked by VeriPB 3.0.2 (`s VERIFIED UNSATISFIABLE`);
   - an LRAT proof from CaDiCaL 3.1, checked by lrat-check;
   - a DRAT proof, checked by drat-trim.

   The formula is a pseudo-Boolean one: one 0/1 variable per point, two rows per line. All three shapes are normalised
   by the same three symmetry-breaking units. The same three certificates were also produced for the minimal cores
   (MUS) of all three shapes. The proofs are 10–43 MB each and are stored outside the repository. This directory keeps
   only their sha256 prefixes and the scripts that regenerate them.
2. **The core is the whole off-pencil plane (solid, q = 7; a symmetry consequence).** In the normalised formula,
   remove the 19 lower-bound rows that the units already satisfy. Every one of the remaining 79 off-pencil rows is
   *necessary*: it lies in every unsat core. For each row, deleting that row alone makes the instance SAT, with a
   re-checked model. Since every SAT witness is valid without normalisation, and the group
   G0 = {(x,y,z) ↦ (x, by+cx+dz, z)} fixes O and every pencil line and is transitive on the 49 lines not through O
   (y = mx + t ↦ y = (bm+c)x + (bt+d)), the unnormalised statement is: **all 98 off-pencil rows (49 LB + 49 UB) are
   necessary** for U2 and U3; the 19 "trivial" LB rows are trivial only because of the units (review R1). Two solves
   (one UB, one LB) already imply this, so the result is a symmetry consequence of one critical row (cf. symmetric MUS
   extraction, Bleukx et al., arXiv:2412.13606).

   Deletion-based group MUSes of the *normalised* formula (SB units and O hard) have size 94 for U3 and U2 (4 and 3
   seeds) and 96 for B0. Within the normalised formula they need all 8 pencil upper bounds plus some 3 of the 8 pencil
   lower bounds. **This "3 pencil lower bounds suffice" is a normalisation artefact (refuted in review R2):** the units
   force x = 0 to its required load and so silently replace EL(x=0). In the unnormalised problem all 56 three-subsets of
   pencil lower bounds are SAT, and 42 of the 70 four-subsets are UNSAT (U2 and U3); the unnormalised core needs at
   least 4 pencil lower bounds. B0's normalised MUS uses no ℓ∞ row (confirmed; EL(x=0) is again absorbed by the units).
3. **The violation must be large (numerical).** Every satisfying model found of "all rows except UB(L)" gives the line
   L load 6, 7 or 8, out of q + 1 = 8 points (a property of the models found). Replacing UB(L) by "load ≤ 5" leaves the
   instance UNSAT for the 12 (shape, line) pairs tested here (6 lines × {U2, U3}, CaDiCaL, no proof log). A one-line
   relaxation is not group-invariant, so this needs all lines: the review ran all 49 lines × {U2, U3} with units, all
   UNSAT (independent encoding, no proof log), which with the orbit argument gives "one line ≤ 5, all others ≤ 4" UNSAT
   for every line at q = 7. **Numerical only.**
4. **Same at q = 8 (sampled).** For U3 at q = 8, which W38 certified UNSAT, all 10 randomly sampled off-pencil rows are
   critical: 6 upper bounds and 4 lower bounds, with re-checked SAT models. By the orbit argument, one UB and one LB
   check already imply the whole unnormalised q = 8 statement.
5. **Answer to the lens question: no small configuration.** No sub-plane, conic, triangle or other bounded
   configuration is a core. Any *axiom-level* refutation whose axioms are these rows must use all 98 off-pencil rows,
   because the set of axioms it uses is itself an unsat subset; this follows from symmetry. It does not rule out a
   short global argument (counting and polynomial proofs use all lines symmetrically anyway). So there is nothing
   smaller than the whole instance to lift to q = 13. At q = 13 the whole instance is already excluded by c(PG(2,13)) = 5. This mirrors
   the W19 Theorem G phenomenon ("every refutation uses the upper bound of every line") inside the pencil-restricted
   shapes.

ROUTE TO PROOF: no. The NO verdict rests on W43 (pair counting fails) together with the absence of any proper
sub-configuration core; it does not rest on criticality alone, which is forced by symmetry (§4).

## 1. Instances and encoding

Setting: PG(2,7), O = (0:1:0). The pencil at O is the 7 verticals x = c together with ℓ∞. A (1..4)-set S has
1 ≤ |S ∩ L| ≤ 4 for every line L.

| shape | source | definition |
|---|---|---|
| U3 | W38 | O ∈ S, every pencil line has load exactly 3 (so \|S\| = 2q+3 = 17) |
| U2 | W43 | O ∉ S, every pencil line has load exactly 2 (so \|S\| = 2q+2 = 16) |
| B0 | W34-c1 | O ∉ S, every vertical has load exactly 2, and ℓ∞ is an ordinary line (load in [1,4]) |

**Groups** (`scripts/inst.py`). There is one pseudo-Boolean row per group:
- LB:j is "load(j) ≥ 1" and UB:j is "load(j) ≤ 4", for every line j that is not a fixed pencil line;
- EL:j is "load(j) ≥ k" and EU:j is "load(j) ≤ k", for every fixed pencil line;
- O is the unit for x_O;
- SB:0–2 are the units (0,0), (0,1), (1,0) ∈ S.

This is the symmetry-breaking scheme A of W38 and W43, and the units of W34-c1. All three papers prove it valid for these
shapes: the stabiliser of O contains (x, y) ↦ (x, by + cx + d), which fixes every pencil line. It is 2-transitive on the
affine points of x = 0 and then transitive on those of x = 1. In U3, U2 and B0, the line x = 0 has ≥ 2 affine points
and x = 1 has ≥ 1.

**Counts.** Each shape has 118 groups: 57 lines × 2 rows, plus O, plus 3 units.

**Line labels.** Lines are indexed like points:
- j < 49 is the line a x + b y + 1 = 0 with (a, b) = (j div 7, j mod 7);
- j = 49 + c is the line c x + y = 0;
- j = 56 is x = 0.

So ℓ∞ = 0, the pencil is {0, 7, 14, 21, 28, 35, 42, 56}, and line 7a is x = −1/a.

**Trivially satisfied rows.** The 19 lines through a unit point are blocked by the units. Their LB rows are trivially
satisfied, and they never occur in a core. These lines are:
- j = 7a + 6, through (0,1);
- j = 43..48, through (1,0);
- j = 49..55, through (0,0).

**CNF.** Each row is encoded binomially, so there are no auxiliary variables. For the MUS runs, each group gets a
selector literal.

**Encoding controls (solid).** The same encoding with the same units is SAT, with re-checked models, exactly where the
shapes exist:
- U3 at q = 5 (|S| = 13);
- U3 at q = 9 (|S| = 21);
- U2 at q = 9 (|S| = 20);
- B0 at q = 9 (|S| = 20).

See `out/controls.jsonl`. q = 27 was not run: by W38, no U3 set is known there, so it is not a positive control.

## 2. Certificates (solid)

`scripts/certify.py` runs three solver/checker pairs:
- RoundingSat `--proof-log` followed by VeriPB 3.0.2. VeriPB checks against the OPB file of exactly the rows listed.
- CaDiCaL 3.1 `--lrat --binary=false` followed by lrat-check.
- CaDiCaL DRAT followed by drat-trim.

Full results: `out/certify_q7.jsonl`. Ignore its `lrat` fields: the first run wrote binary LRAT, which lrat-check does
not read. The corrected LRAT re-run is `out/lrat_recheck_q7.txt`, all `c VERIFIED`. VeriPB prints a warning about
"unchecked deletion"; this weakens only solution preservation, not the UNSAT verdict.

| instance | rows | OPB sha256 | RS conflicts | RS s | VeriPB | .pbp sha / MB | LRAT sha / MB | DRAT sha |
|---|---|---|---|---|---|---|---|---|
| U3 full | 118 | 9472a509fe27d9c9 | 185,551 | 11.9 | VERIFIED 1.5 s | e80c16cd34ef12d0 / 37.2 | 15b59a72bdc92002 / 10.8 | 6aa2863bebe2420c |
| U3 MUS | 94 | 11b22af5d57cf0ee | 173,393 | 11.3 | VERIFIED 1.3 s | 7af8ba42cd416ee0 / 33.8 | 7798cc38a81ef377 / 12.2 | d2a4ed0336c15a83 |
| U2 full | 118 | 882f88522e1a3d48 | 187,434 | 12.4 | VERIFIED 1.4 s | dc8141f6cd3f7410 / 37.7 | d5d43282ecd9abbc / 10.9 | 7262b309766d45d0 |
| U2 MUS | 94 | 6b8dc9945ef65898 | 165,722 | 10.9 | VERIFIED 1.3 s | 0d50d6e316ba2925 / 32.2 | f7e3cd8b3acf6962 / 11.3 | d5d31a9467fc2b97 |
| B0 full | 118 | ad3cb1f199a3b354 | 213,645 | 13.9 | VERIFIED 1.6 s | baf7d2cc225c37fd / 42.7 | 7413de1c4f7ddf60 / 17.3 | b509b67fb27dd263 |
| B0 MUS | 96 | 2168e1ce87a3a61b | 209,280 | 13.0 | VERIFIED 1.6 s | a4dc5b0a52238b52 / 40.9 | 5b1167e117760fd0 / 16.4 | a6b88d8e58726ed9 |

Proofs are not byte-reproducible across solver builds, so the sha prefixes identify this run's files only. The OPB/CNF
prefixes are deterministic.

These encodings and certificates are different files from the DRAT/LRAT certificates of W34-c1 (B0), W38 (U3) and W43
(U2). The verdicts agree. The cutting-planes certificates for these three shapes were not found in the repo.

**Logical status.** VeriPB proves that the rows plus the 3 units are infeasible. The symmetry argument of §1 then gives
"no U3 / U2 / B0 set exists in PG(2,7)". The certificate itself is a CDCL-style cutting-planes derivation with about
1.7–2.1·10⁵ conflicts. It is not a short human-readable proof. The derived cuts were not mined (that would repeat W43).

## 3. Cores

### 3.1 Deletion MUS (solid: every MUS is re-certified UNSAT in §2; minimality by construction)

`scripts/run_mus.py` uses pysat CaDiCaL 1.5.3 with assumptions, deletion with core refinement, and random orders.
SB and O are kept hard.

These are MUSes of the *normalised* formula (SB units and O hard). Their pencil parts are not cores of the actual
problem (review R2; see §0 item 2).

| shape | seeds | MUS size | off-pencil rows in MUS | pencil rows in MUS |
|---|---|---|---|---|
| U3 | 4 | 94, 94, 94, 94 | all 79 non-trivial (49 UB + 30 LB) | all 8 EU + 3 EL. The 3 vary: {ℓ∞, x=2, x=4}, {ℓ∞, x=6, x=3}, {x=3, x=2, x=1} (twice) |
| U2 | 3 | 94, 94, 94 | the same 79 | all 8 EU + 3 EL: {ℓ∞, x=2, x=4}, {ℓ∞, x=6, x=3}, {x=3, x=2, x=1} |
| B0 | 1 | 96 | the same 79 | EL and EU of x = 1..6, EU of x = 0. **No ℓ∞ row.** |

The 94 count is 79 + 11 pencil rows + O + 3 SB, and 96 is 79 + 13 + 1 + 3. Files: `out/mus_q7_*.jsonl`, and
`out/mus_q7_*_seed0.labels.json` for the certified seed-0 cores.

### 3.2 Necessary rows (solid)

`scripts/families.py nec` tests, for each of the 118 groups g, whether "all groups except g" is satisfiable. If it is SAT,
then g lies in every unsat subset. For U2, each SAT model is re-checked: the only violated row is g. For U3, this was
done on 8 representatives.

- **U3: 79 of 118 groups are necessary** (`out/nec_q7_U3.json`, 278 s). They are exactly the 49 UB rows and the 30
  non-trivial LB rows of the off-pencil lines.
- **U2: the same 79** (`out/nec_q7_U2.json`, 211 s, every model re-checked).
- No single pencil row (EL or EU), and not the O unit, is necessary. Each can be dropped alone and the instance stays
  UNSAT. Caveat (review R3): for EL(x=0), EL(x=1), and O in U2, the scheme-A units are not WLOG once that row is
  dropped; the review confirmed these cases UNSAT with relocated units (e.g. (1,0), (1,1), (2,0); for U2 with O ∈ S,
  units (0,0), (1,0)). This check is the review's, not reproduced by this directory's scripts.
- By the orbit argument (§0 item 2), the unnormalised necessary set is all 98 off-pencil rows.

**Proposition 1 (solid, computer-verified, q = 7).** Normalise U3 or U2 by the units (0,0), (0,1), (1,0) ∈ S. Then for
every line L not through O:
- there is a set S_L satisfying every constraint except "load(L) ≤ 4";
- if L misses the three unit points, there is a set S'_L satisfying every constraint except "load(L) ≥ 1".

Consequently, every axiom-level refutation of the normalised U3 or U2 must use all 79 non-trivial off-pencil rows, and
(by the transitivity of G0 on the 49 off-pencil lines, review R1) every refutation of the unnormalised system must use
all 98 off-pencil rows. This holds for resolution, cutting planes, Nullstellensatz, or a case analysis written in terms
of these axioms, because the axioms such a refutation uses form an unsat subset. It is a symmetry consequence of one
critical UB row and one critical LB row.

**Families** (`out/families_q7.jsonl`). The following relaxations are each SAT for both U3 and U2:
- all LB rows dropped;
- all UB rows dropped;
- all EL rows dropped;
- all EU rows dropped;
- all LB and EL rows dropped.

So both sides of the (1..4) condition are needed, which is the trivial half of Proposition 1.

### 3.3 Size of the violation (numerical)

- The near-witnesses S_L violate UB(L) heavily. For U2, the 49 off-pencil lines give load(L) = 6 (33 lines),
  7 (15 lines) and 8 (1 line). The U3 samples give 6 or 7. A line of the full load 8 = q + 1 means L ⊆ S. So the
  near-witnesses are "a line, or most of one, plus a transversal" blocking sets, the trivial kind.
- `scripts/relax5.py`: replace UB(L) by "load(L) ≤ 5" for L ∈ {1, 6, 13, 26, 43, 49}. Both U2 and U3 stay **UNSAT** in
  all 12 cases (CaDiCaL, 2–3.5 s each, no proof log). A one-line relaxation is not group-invariant, so 12 cases alone
  say nothing general. The review ran all 49 off-pencil lines × {U2, U3} with units: all UNSAT (independent encoding,
  no proof log). With the orbit argument this gives, numerically, that at q = 7 the obstruction cannot be repaired by
  letting one line carry 5 points.
- The LB near-witnesses (one external line) exist for all 30 lines.

### 3.4 q = 8 sample (solid for the samples)

For U3 at q = 8, which is UNSAT by W38's DRAT certificate, `scripts/nec_sample.py` was run with Glucose 4 and a 30 s cap
per solve. Dropping each of 6 random UB rows gives SAT, with loads 7, 8, 8, 8, 9, 9 (q + 1 = 9). Dropping each of 4
random non-trivial LB rows gives SAT, with load 0. That is 10 of 10 critical. All models were re-checked
(`out/nec_sample_q8_U3.jsonl`). The full necessary set at q = 8 was not computed: each UNSAT call there costs about 80 s
with scheme A.

## 4. What the cores say about a human proof (lens question)

**No sub-configuration (solid).** A proof built from a small configuration would show that a sub-system on a bounded set
of lines is already infeasible. Examples:
- a Fano sub-plane: PG(2,7) has no PG(2,2) sub-plane, and any 7 lines are far fewer than 79 rows;
- the 8 tangents or secants of a conic;
- a triangle with its pencils.

Proposition 1 excludes every such sub-system, together with the pencil rows and units. Every unsat subset contains all
49 off-pencil upper bounds and all 49 off-pencil lower bounds (unnormalised; 30 non-trivial ones under the units). The
q = 7 obstruction is **critical**: deleting any single off-pencil line constraint makes the configuration realisable.
This is forced by the transitivity of G0 once one row is critical (review R1), so it carries little information beyond
"the obstruction is not a proper sub-configuration". It does not exclude a global counting or polynomial proof; what
W43 excluded is pair counting, not all global aggregation.

**What remains flexible.** On the pencil:
- no single pencil row is necessary (with the R3 caveat);
- in the unnormalised problem every 3-subset of pencil lower bounds is SAT, and 42 of the 70 4-subsets are UNSAT, so
  at least 4 pencil lower bounds are needed (review R2; the normalised "3 suffice" is an artefact of the units);
- for B0's normalised MUS, ℓ∞ is irrelevant.

Lifting "the core" to q = 13 therefore means lifting the whole U2 or U3 system. At q = 13 that system is already
excluded by c(PG(2,13)) = 5 (computer-assisted, `paper/pg13`). Also, W38 found the system undecided at q = 11 after
300 s. So no smaller q = 13 test exists, and none was run.

**What a proof would have to look like (heuristic).** Three facts constrain it:
- the cores are global (Proposition 1);
- the violation must be large (load ≥ 6, from §3.3);
- W43 found the per-point / per-pencil-line / pair-counting model feasible for U2 and U3 at q = 7, so no counting proof
  at that order exists.

Together these say that a human proof must aggregate information from all 49 off-pencil lines in a way finer than pair
counts. A natural candidate is the Rédei polynomial of the affine part, a global object. Under it, every one of the
q directions is "near-cube" (W34-c1 Lemma 4, W38 §4). That is the W16 2/3 barrier, and nothing here circumvents it.

**Primality.** Nothing in the cores refers to q being prime:
- U2 and U3 exist at q = 9, so the q = 7 obstruction is q-specific;
- the q = 8 sample shows the same criticality at a prime power;
- the cores are whole-plane objects at both orders.

So the cores carry no visible signature of q = 7 being prime (heuristic).

## 5. Labels

- **Solid:**
  - the VeriPB, LRAT and DRAT certificates for U3, U2 and B0 at q = 7, full and MUS;
  - the encoding controls at q = 5, 9;
  - Proposition 1 (79 of 118 necessary rows normalised; all 98 off-pencil rows unnormalised by symmetry, U3 and U2),
    with re-checked models; a symmetry consequence;
  - the MUS sizes 94, 94, 96 of the normalised formula;
  - the q = 8 sample (10 of 10 critical);
  - near-witness loads 6–8 (for the models found).
- **Numerical:** "UB(L) relaxed to ≤ 5 stays UNSAT" (12 cases here; all 49 lines × {U2, U3} in review; no proof log).
- **Heuristic:**
  - "a human proof must aggregate all off-pencil lines beyond pair counting";
  - "no primality signature".
- **Refuted:** the hope, stated in the lens, that the U2/U3 core at q = 7 is a small configuration (a sub-plane, conic or
  triangle pattern). Every unsat core contains all 98 off-pencil rows (79 non-trivial under the normalisation).
- **Refuted (review R2):** "3 pencil lower bounds suffice" / "8 EU + 3 EL suffice"; true only inside the normalised
  formula. Unnormalised: all 3-subsets SAT, ≥ 4 needed (42/70 4-subsets UNSAT).
- **Novelty:** the cutting-planes certificates for U2, U3 and B0, the necessary-row computation and the "≤ 5" robustness
  test were not found in the repo / literature read. The criticality of all off-pencil rows is a symmetry consequence
  (cf. arXiv:2412.13606 for symmetric MUS extraction). The phenomenon "every refutation uses every line's upper bound" is
  W19 Theorem G for the full problem; this is the pencil-restricted analogue, with lower bounds included.

## 6. Files and reproduction

- `scripts/plane.py`: copied from W38.
- `scripts/inst.py`: groups, OPB, CNF.
- `scripts/mus.py`: group solver, deletion MUS, necessary test.
- `scripts/run_mus.py`: MUS runs.
- `scripts/families.py`: relaxation families and necessary rows with re-checked models.
- `scripts/relax5.py`: the "≤ 5" test.
- `scripts/certify.py`: RoundingSat + VeriPB, CaDiCaL LRAT + lrat-check, DRAT + drat-trim.
- `scripts/control.py`: encoding controls.
- `scripts/nec_sample.py`: q = 8 sample.
- `scripts/tools.py`: tool paths, taken from the environment variables W45_BIN and W45_WORK.
- `scripts/regen.sh`: regenerates everything, about 25 CPU-min. Proofs go to $W45_WORK, outside the repository.

Outputs are in `out/` (§§2–3). Hygiene (review R5): the duplicate U2 block in `out/families_q7.jsonl` was removed;
the 4th U3 MUS seed, `out/lrat_recheck_q7.txt` and `out/nec_q7_U3_sample.json` come from manual runs not in
`regen.sh` (noted there); the `lrat`/`lrat_sha` fields of `out/certify_q7.jsonl` are marked INVALID (binary LRAT),
the valid LRAT data being `out/lrat_recheck_q7.txt`.

Wasted compute: two runs without symmetry-breaking units (U2 by CaDiCaL, and the noSB family for U3) did not finish in
about 2 and 10 minutes. They were stopped and are not reported as results.

## 7. TRIED_LOG entry draft

### W45-q7-core-extraction — VeriPB certificates and minimal unsat cores for the q = 7 pencil instances U2, U3, B0
- **Wave / dir:** wave 45, `2026-12-13_wave45_q7_core_extraction/`
- **Direction:** NO (lower bound), restricted shapes. Sequel to W34-c1, W38-pencil-uniform-c4,
  W43-pencil-variance-ladder and W43-cp-certified-mining (whose untried variant this is).
- **Method & exact parameters:**
  - The formula: one 0/1 variable per point, rows LB/UB per line and EL/EU per pencil line, O unit, and units
    (0,0), (0,1), (1,0) ∈ S (scheme A).
  - Certificates: RoundingSat + VeriPB 3.0.2, CaDiCaL 3.1 LRAT + lrat-check, DRAT + drat-trim. Proofs are kept outside
    the repo (hashes only).
  - Group MUS by deletion (pysat CaDiCaL, 3–4 seeds), the necessary-row test over all 118 groups, the relaxation
    families, and a "≤ 5" relaxation of one line.
  - q = 8 U3 sampled criticality (10 rows). Controls U3 at q = 5, 9 and U2, B0 at q = 9 SAT.
  - About 40 CPU-min.
- **Outcome:** reviewed (review.md): GO for the certificates and data after R1–R6; two headline claims corrected.
  - U3, U2, B0 at q = 7 are UNSAT with VeriPB, LRAT and DRAT certificates (≈ 1.9·10⁵ RoundingSat conflicts, 32–43 MB
    .pbp each), for the full instances and for the MUS.
  - Normalised-formula MUS sizes are 94 (U3), 94 (U2) and 96 (B0).
  - **Every core contains all off-pencil rows:** 79 non-trivial ones under the units; unnormalised, all 98 (49 LB +
    49 UB) by the orbit argument (G0 transitive on the 49 off-pencil lines). A symmetry consequence of one critical row.
  - CORRECTED (review R2): "8 EU + 3 EL suffice" is a normalisation artefact. Unnormalised, all 56 three-subsets of
    pencil lower bounds are SAT and 42/70 four-subsets UNSAT: ≥ 4 needed. B0's normalised MUS uses no ℓ∞ row.
  - Near-witnesses have the dropped line at load 6–8 (of 8). Relaxing one line to ≤ 5 stays UNSAT (12 / 12 here; all
    49 lines × {U2, U3} in review; numerical only).
  - q = 8: 10 / 10 sampled rows critical.
  - No sub-plane, conic or triangle core exists. There is nothing smaller than the whole system to lift to q = 13, which
    c(13) = 5 already excludes.
  - No primality signature. ROUTE TO PROOF: no.
- **Why it stopped:** every axiom-level refutation uses all off-pencil rows (forced by symmetry); there is no proper
  sub-configuration core to lift, and W43 shows pair counting is not enough. This does not exclude a short global
  argument. Pencil-restricted analogue of W19 Theorem G.
- **Untried variants:**
  - Full necessary set at q = 8 (≈ 80 s per UNSAT call) and for B0.
  - The smallest k such that "one line ≤ k, all others ≤ 4" is SAT, as a function of q (q = 7: k = 6). Is it ≥ q − 1 for
    all q where U3 / U2 fail?
  - Cores relative to cubes: fixing the pair on x = 2, are the cube cores local?
