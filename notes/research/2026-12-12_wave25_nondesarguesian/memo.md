# Wave 25: c for non-Desarguesian planes, orders 9 to 243

Date: 2026-12-12. Status: research memo (data only).

c(Π) = min over point sets S of Π meeting every line, of the largest line load |S ∩ L|.
Erdős #1159 asks whether c is bounded over **all** finite projective planes.

**Inputs read first:**
- the wave 15 memo (open item 4: "compute c(Hall(25))");
- the wave 22 D memo (semifield planes of order 2^n);
- `notes/research/BARRIERS_INDEX.md`;
- `PRIOR_ART.md`;
- the dossier table `docs/dossier/erdos1159_dossier_2026-12-09/data/known_values.csv`.

**Prior art that matters here:**
- quantavane already computed c = 4 for all four planes of order 9, and c(PG(2,16)) = 4
  (PRIOR_ART.md line 49; RESEARCH_BRIEF_2026-12-05 §0.5).
- Bruen–Fisher: c(PG(2,3^r)) = 4.
- Illés–Szőnyi–Wettl (as reported): c(PG(2,2^r)) ≤ 5 for r even and ≤ 6 for r odd.
- The Illés–Pisinger annealing tables are still unread, so no PG(2,n) value below is claimed as new.

## Résumé (français)

- **Plans construits.** On a construit 22 plans, dont 14 non arguésiens (ordres 9, 16, 25, 27, 32, 64, 81, 243), avec notre propre code. Pour chacun :
  - les axiomes sont vérifiés exactement ;
  - le caractère non arguésien est montré par des configurations de Desargues qui échouent ;
  - un invariant (nombre de droites et de points de translation) sépare Hall, dual de Hall, Hughes et les plans de semi-corps.
- **SOLIDE : c = 4 pour deux plans non arguésiens classiques ; deux valeurs de c, non trouvées dans les sources lues.**
  - Ce sont les plans du corps tordu généralisé (Albert) GTF(27) et GTF(243), avec x∘y = xy − c x³y⁹.
  - Témoins de 54 et 486 points, vérifiés indépendamment ; la borne inférieure 4 vient des moments.
  - Le mécanisme est celui de Bruen–Fisher, « deux graphes additifs ± ℓ(x) et un point ».
    Il marche dans GTF(3^r) pour r = 3 et r = 5, comme dans PG(2,3^r). Il échoue pour r = 4, dans PG comme dans GTF.
  - Valeurs non trouvées dans les sources lues. Celles d'ordre 9 sont connues (quantavane) et seulement recalculées.
- **Ordre 16 : la seule différence observée, mais pas démontrée.**
  - Dans PG(2,16), chacune des 7 classes du sous-groupe de Singer d'ordre 39 est un ensemble à cap 4 (39 points) ; aucune réunion de classes des sous-groupes d'ordre 21 ou 91 ne l'est.
    Les 225 classes cycliques semilinéaires d'ordre 4 donnent aussi un cap 4.
  - Hall(16), son dual et deux plans de semi-corps d'ordre 16 (SF16, SFB16 ; isomorphisme non testé) : cap 5 trouvé, cap 4 jamais trouvé.
  - Pour Hall(16), les 45 classes semilinéaires analogues sont toutes INFEASIBLE (verdict CP-SAT ; certifiées depuis par DRAT, 45/45, voir `review.md` §3).
    De plus, Hall(16) n'a aucun élément d'ordre 13.
  - SAT complet (CaDiCaL, sans symétrie) : voir §4. **Aucun UNSAT** : c(Hall(16)) ∈ {4,5} reste ouvert.
- **Ordres 25, 32, 64 : mêmes bornes supérieures que PG(2,n), sauf GTF(64).**
  - Ordre 25 : 5 pour PG, Hall et dual Hall. Cela fait l'item 4 de la vague 15 : c(Hall(25)) ∈ {4,5}.
  - Ordre 32 : 5 pour PG et pour Knuth.
  - Ordre 64 : 5 pour PG, 6 pour GTF(64). Le cap 5 a été cherché 1300 s dans GTF(64) sans succès (au mieux 1 orbite de droites violée) : ce n'est pas une preuve.
- **Bornes inférieures :** 4 partout, par les moments. Aucune preuve de c ≥ 5 (pas d'UNSAT).
- **Pas de piste vers une réponse NON.**
  - Aucun plan non arguésien ne montre une croissance de c.
  - En caractéristique 3, la famille GTF se comporte comme PG(2,3^r) pour r = 3 et r = 5.
  - Le seul écart (ordre 16) s'explique par une symétrie de Singer propre à PG(2,16), et non par un mécanisme qui croîtrait avec l'ordre.

## 1. Planes and checks

All constructions are ours, in `planes.py`. Everything else (searches, checks) builds on it.

**Translation planes from spreads of GF(Q)²** (affine points (x,y), lines are the cosets of the spread components):
- **PG(2,Q):** the regular spread.
- **Hall(Q), Q = r²:** the regulus {y = mx : m ∈ GF(r)} ∪ {x = 0} is replaced by its opposite regulus
  {(aα, bα) : a, b ∈ GF(r)}, one for each α ∈ GF(Q)*/GF(r)*.
- **Semifield planes:** spreads {(x, x∘m)} ∪ {x = 0} for a presemifield ∘. We checked that ∘ has no zero divisors.
  - **GTF(q):** x∘y = xy − c x^a y^b, with (a,b) = (3,9) for q = 27, 81, 243 and (4,16) for q = 64, and c the first element that gives no zero divisors.
  - **KNUTH32:** Knuth's binary semifield x∘y = xy + (x Tr y + y Tr x)².
  - **SF16, SFB16:** two presemifields that are 2-dimensional over GF(4) (formula in `sf16`). We did not test whether SF16 and SFB16 are isomorphic.
- An earlier candidate x∘y = xy⁴ + c x⁴y over GF(16) turned out to be Desarguesian (0 Desargues failures), so it was dropped.

**Other planes:**
- **Dual Hall (DHALL):** points and lines of Hall(Q) swapped.
- **HUGHES9:** the regular nearfield N of order 9, with a∘b = ab if b is a square and a³b otherwise. We checked associativity and (a+b)∘c = a∘c + b∘c.
  - Points: N³∖0 modulo right scalars.
  - Lines: the images of {x + t∘y + z = 0}, for t ∈ {1} ∪ (N∖GF(3)), under the powers of a Singer matrix of order 13 over GF(3).

**Checks (`plane_check`, `light_desargues`):**
- *Axioms, exact.* Every pair of points lies on exactly one line, and dually. The test counts all ordered pairs with `bincount`, so it is exact for N ≤ 7000.
- *Axioms for order 243.* There we check the spread property exactly instead: Q+1 additive subgroups of size Q that partition GF(Q)²∖0. By André / Bruck–Bose this is equivalent to the axioms.
- *Non-Desarguesian.* We count failing random Desargues configurations: 3000 tested on the full plane, or 300 with only affine points for order 243.
- *Invariant.* We count translation lines and translation points: lines ℓ for which (O,ℓ)-Desargues with O ∈ ℓ held in all 60 sampled configurations.
  - For orders 9 and 16 every line is tested. For larger orders a sample of 42–44 lines is tested.
  - This sampled count is a separating invariant, not an exact one. It gives false positives: for GTF27 and GTF64 it reported 2 / 2, but the exact count (Hall's quasifield criterion, `review.md` §1) is 1 / 1, as it must be for a non-Desarguesian translation plane.

| plane | n | axioms | Desargues failures | transl. lines / points |
|---|---|---|---|---|
| PG9 | 9 | ok | 0/3000 | 91 / 91 (all) |
| HALL9 | 9 | ok | 2272/3000 | 1 / 0 |
| DHALL9 | 9 | ok | 2281/3000 | 0 / 1 |
| HUGHES9 | 9 | ok | 2359/3000 | 0 / 0 |
| HALL16 | 16 | ok | 2571/3000 | 1 / 0 |
| DHALL16 | 16 | ok | 2611/3000 | 0 / 1 |
| SF16 | 16 | ok | 2593/3000 | 1 / 1 |
| SFB16 | 16 | ok | 2759/3000 | 1 / 1 |
| HALL25 | 25 | ok | 2598/3000 | 1 / 0 (sample) |
| DHALL25 | 25 | ok | 2561/3000 | 0 / 1 (sample) |
| GTF27 | 27 | ok | 2851/3000 | 1 / 1 (exact, `review.md` §1; sampled test gave 2 / 2, false positive) |
| KNUTH32 | 32 | ok | 2898/3000 | 1 / 1 (sample) |
| GTF64 | 64 | ok | 2947/3000 | 1 / 1 (`review.md` §1; sampled test gave 2 / 2, false positive) |
| GTF81 | 81 | spread ok | 293/300 (affine) | not computed |
| GTF243 | 243 | spread ok | 293/300 (affine) | not computed |
| PG16, 25, 27, 32, 64 / PG81, 243 | | ok / spread ok | 0 / 0 (affine) | all / not computed |

- The four planes of order 9 are pairwise distinguished by the invariant, as expected for PG, Hall, dual Hall and Hughes.
- The full log is in `plane_checks.txt`.

## 2. Results: bounds on c

**How the upper bounds were found:**
- *Plain local search* (`lsearch.c`).
- *Group-invariant search* (`symsearch.py`, `cyclic_scan.py`):
  - S is a union of orbits of a small collineation group H, built from translations, maps (x,y) ↦ (a x^s, b y^s) and shears;
  - each map is checked to preserve the spread before use;
  - the orbit problem is solved by a weighted local search (`wsearch.c`) or by CP-SAT with one worker.
- *Two-graph ansatz* (`twograph.py`, §3).

**How the witnesses were checked:** every witness was re-checked by `check_witness.py`. It rebuilds the plane, re-checks the axioms and recomputes every line load. Output is in `check_witness.out`.

**Lower bound:** everywhere it is c ≥ 4, from the two moment identities (valid in every plane of order ≥ 5).

| plane | n | c upper (witness, \|S\|) | lower | status | PG(2,n) at the same order |
|---|---|---|---|---|---|
| HALL9, DHALL9, HUGHES9 | 9 | 4 (`*9_c4`, 20 / 20 / 21) | 4 | c = 4 (known, quantavane) | 4 (`PG9_c4`, 22) |
| HALL16 | 16 | 5 (`HALL16_c5`, 43) | 4 | c ∈ {4,5}; cap 4 not found | **4** (`PG16_c4`, 39; known) |
| DHALL16 | 16 | 5 (41) | 4 | c ∈ {4,5}; cap 4 not found | 4 |
| SF16 / SFB16 | 16 | 5 (41 / 43) | 4 | c ∈ {4,5}; cap 4 not found | 4 |
| HALL25 | 25 | 5 (`HALL25_c5`, 64) | 4 | c ∈ {4,5} | ≤ 5 (`PG25_c5`, 45); repo wave 15 gave the same |
| DHALL25 | 25 | 5 (62) | 4 | c ∈ {4,5} | ≤ 5 |
| **GTF27** | 27 | **4** (`GTF27_c4`, 54) | 4 | **c = 4 (solid)** | 4 (`PG27_c4`, 54; Bruen–Fisher) |
| KNUTH32 | 32 | 5 (`KNUTH32_c5`, 69) | 4 | c ∈ {4,5} | ≤ 5 (`PG32_c5`, 61) |
| GTF64 | 64 | 6 (`GTF64_c6`, 191) | 4 | c ∈ {4,5,6}; cap 5 not found (1300 s; best: 1 violated line orbit, \|H\| = 189) | ≤ 5 (`PG64_c5`, 129; ISW reported 5); `PG64_c6` (191) also stored |
| GTF81 | 81 | not determined | 4 | open here (§3) | 4 (Bruen–Fisher) |
| **GTF243** | 243 | **4** (`GTF243_c4`, 486) | 4 | **c = 4 (solid)** | 4 (`PG243_c4`, 486; Bruen–Fisher) |

**How to read the table:**
- **Solid:** the c = 4 rows. A verified witness plus the moment bound give exact values. This holds for GTF27, GTF243, the order-9 planes and PG(2,16), 27, 243.
- **Certified solver verdicts:** the 45 INFEASIBLE CP-SAT runs for Hall(16) in §2.1, since re-run with an independent encoding and DRAT-certified 45/45 (CaDiCaL + drat-trim; source: `review.md` §3). Each one only excludes sets invariant under that particular group.
- **Not evidence:** every "cap 4 not found" and "cap 5 not found". These are failed searches that run under time limits and restrict the symmetry.

### 2.1 The order-16 gap

**PG(2,16) side (`singer16.py`).**
- Model PG(2,16) as GF(4096)*/GF(16)*. Then the trace-zero difference set gives the lines.
- An exhaustive check over unions of cosets of Singer subgroups shows:
  - each of the 7 cosets of the subgroup of order 39 is a cap-4 set of 39 points;
  - the 39-point witness from our group search has the same line type (1, 2, 4) with multiplicities 117 / 39 / 117;
  - no union of cosets of the subgroups of order 21 or 91 has cap 4.
- With `cyclic_scan.py`: all 225 cyclic groups generated by one semilinear map (x,y) ↦ (a x², b y²) give a cap-4 set. These are the groups of order 4 that preserve the spread, counted up to their orbit partition.

**Hall(16) side.**
- Only 45 such groups preserve the spread. For every one of them the orbit model is INFEASIBLE at cap 4 (CP-SAT verdict; independently re-run and DRAT-certified 45/45 in `review.md` §3).
- Random groups made of translations, semilinear maps and products of the two, of order ≤ 64, found no cap-4 set:
  - for Hall(16): 164 groups with local search (3·10⁶ steps each) and 108 with CP-SAT (20–45 s each; INFEASIBLE or UNKNOWN);
  - for the dual: 171 groups; for SF16 and SFB16: 144 and 174 groups (local search only). SF16 and SFB16 have no maps (a x^s, b y^s) in our coordinates, so for them only translations and shears were used.
- Hall(16) has kernel GF(4), so its translation complement lies in ΓL(4,4). Thirteen does not divide |GL(4,4)|, so Hall(16) has no collineation of order 13. The Singer-type orbits that give cap 4 in PG(2,16) cannot occur in Hall(16).
- **This explains why the symmetric search fails. It does not prove c(Hall(16)) = 5.**

### 2.2 Wave 15 item 4

c(Hall(25)) ≤ 5, with a witness of 64 points (`HALL25_c5`, found under a group of order 4). The same bound holds for the dual. A cap-4 search on PG25 and HALL25 found nothing: 400 s each with groups of order ≥ 3 and local search, so this is not evidence. Like c(PG(2,25)), c(Hall(25)) stays in {4,5}.

## 3. The two-graph construction in characteristic 3 (Bruen–Fisher style)

**The construction.** In a translation plane of order q = 3^r with affine points (x,y) ∈ GF(q)², take an additive ℓ(x) = Σ aᵢ x^{3^i} and

  S = {(x, ℓ(x))} ∪ {(x, −ℓ(x))} ∪ {P},

where P is the ideal point through which all the lines missed by the two graphs pass, if such a point exists. Then |S| = 2q.

**Why it works in PG(2,3^r) with ℓ = x³:**
- A line y = mx + b meets the graph of ±ℓ in a coset of ker(mx ∓ x³), of size 3 or 1, according as ±m is a square or not.
- −1 is a non-square in GF(3^r) exactly when r is odd. So for r odd the two kernels never both have size 3.
- This is our reconstruction of the mechanism. We have not checked it against the text of Bruen–Fisher Thm 12.

**Computations (`twograph.py`):**
- PG27 and GTF27: we went through all 27³ − 1 additive ℓ. Exactly 52 give cap 4 in each plane. In GTF27 one of them is ℓ(x) = x + x⁹.
- PG243: ℓ = x³, x⁹, x²⁷ and x⁸¹ all give cap 4.
- GTF243: among x, x³, x⁹, x²⁷, x⁸¹, x + x⁹ and x + x⁸¹, only ℓ = x⁹ gives cap 4. Witness `GTF243_c4`, verified.
- r = 4 (PG81, GTF81): x³, x⁹ and x²⁷ in PG81, and 3000 random ℓ in GTF81, all leave the missed lines non-concurrent.
  - So the ansatz needs r odd, as the mechanism predicts.
  - (Bruen–Fisher still give c(PG(2,81)) = 4 by their theorem. Our reading of their construction may be incomplete.)
  - We did not determine c(GTF81). A 600 s group search stopped at 26 violated lines.

**What this suggests (not proved).** For an odd r and a semifield plane of order 3^r, a suitable additive ℓ makes

  dim ker(R_m − ℓ) + dim ker(R_m + ℓ) ≤ 1 for all m ≠ 0, where R_m(x) = x∘m,

and then c = 4. If this holds for all generalized twisted fields of order 3^r with r odd, it gives an infinite family of non-Desarguesian planes with c = 4. A proof would need a character-sum or rank argument for the linearised polynomials x∘m ∓ ℓ(x). It was not attempted.

## 4. Lower bounds: attempt at c ≥ 5

**Plain SAT encoding (`sat_cap.py`):**
- one Boolean variable per point;
- one clause per line;
- a totalizer at-most-4 per line;
- no symmetry breaking (none was justified in the time available).

**Calibration on PG(2,16) at cap 4:**
- The CNF has 19 383 variables and 56 784 clauses.
- PG(2,16) is known to be SAT (`PG16_c4`).
- CaDiCaL 1.5.3, run through python-sat on one core, did **not** find a solution in about 930 s. We then stopped it: the in-process interrupt did not work, and the process was killed.

**Consequence:** on these instances a plain-SAT UNKNOWN carries no information. So we did **not** spend the remaining time on a plain run for Hall(16). Status: **no solver verdict, no certificate**, for every plane.

Deciding cap 4 in Hall(16) needs a structured split, as was done for q = 13 in this repo. See §6.

**Bottom line:** no plane has a proof of c ≥ 5. Every lower bound in the table is the moment bound 4.

## 5. Does any non-Desarguesian plane behave differently, and is there a route to NO?

**Differently?**
- **Only at order 16, and only as search evidence.**
  - PG(2,16) has cap-4 sets. They are orbits of a Singer subgroup of order 39, and the semilinear groups of order 4 find them every time.
  - Hall(16), dual Hall(16) and two semifield planes of order 16 (SF16, SFB16; possibly isomorphic, not tested) gave only cap 5. None of them has a Singer-type cyclic group.
  - If c(Hall(16)) = 5 were proved, Hall(16) would be the first plane known where c exceeds the Desarguesian value at the same order.
- **Everywhere else, no difference.**
  - Order 9: all four planes have c = 4.
  - Orders 25 and 32: the same upper bound 5.
  - Orders 27 and 243: the same exact value 4, with sets of the same line type.
  - Order 64 is the one place where the non-Desarguesian bound is worse: 6 for GTF(64) against 5 for PG(2,64). This is a failed 1300 s search, not evidence.

**Route to NO (a family with c → ∞)?**
- **Nothing here points to one.**
  - The non-Desarguesian behaviour we saw is at most +1 at a single order. It comes from the absence of one symmetry group, not from a mechanism that grows with n.
  - In characteristic 3 the generalized twisted fields keep c = 4 at r = 3 and r = 5, by the same additive mechanism as Bruen–Fisher.
  - In characteristic 2, SF16, SFB16 and KNUTH32 sit at ≤ 5 and GTF64 at ≤ 6. This is consistent with a bounded c, like ISW for PG(2,2^r). It answers the wave 22 D question only empirically, up to order 64.
- **What would make non-Desarguesian planes useful for NO.**
  - We would need a family whose collineation group is small and which has no subfield-like structure: no Baer subplanes, no additive graphs over a small prime field.
  - Every family built here, and every known family of non-Desarguesian planes we can construct cheaply, is a translation plane or a dual of one over a small prime field. These carry exactly the additive structure that the bounded constructions use.
  - Prime order is still the only place where nothing of this kind is available. There only PG(2,p) is known.
- **Recommendation:** do not invest in non-Desarguesian planes as a route to NO. The two concrete follow-ups are below.

## 6. Next steps

1. **c(Hall(16)): decide cap 4.** Use cube-and-conquer with isomorph rejection under Aut(Hall(16)), which is large (translations of order 256 times the complement), with DRAT on every cube. This is the only result here that could show a non-Desarguesian plane with c above PG at the same order.
2. **Prove the GTF statement of §3** for all odd r. This would give an infinite non-Desarguesian family with c = 4 (a positive-side result).
3. **Read Bruen–Fisher Thm 12** for even r. Then check whether their r-even construction transfers to GTF81.

## Files (this directory)

- **Construction:** `planes.py` builds all planes and holds the checks `axioms`, `plane_check`, `spread_check` and `light_desargues`.
- **Searches:**
  - `lsearch.c`: plain focused local search;
  - `wsearch.c`: weighted local search on orbit problems;
  - `symsearch.py`: random group-invariant search;
  - `cyclic_scan.py`: all semilinear cyclic groups;
  - `twograph.py`: the §3 ansatz;
  - `singer16.py`: Singer cosets in PG(2,16);
  - `sat_cap.py`: SAT encoding.
- **Witnesses:** `witnesses/NAME_cC.txt`. Line 1 is "# NAME C", line 2 says how the set was found, line 3 lists the point indices in the numbering of `planes.build(NAME)`.
- **Verification:**
  - `check_witness.py` is the independent checker, with output in `check_witness.out`;
  - `plane_checks.txt` holds the plane checks;
  - `SHA256SUMS` covers the files.
- **Run logs:** local scratch (not committed).
