# Prior art for c(PG(2,q)), checked 2026-12-03 (fourth pass; previous passes 2026-11-30, 2026-12-02)

Rule: nothing may be called "new" unless this file is re-checked first and updated with the date.
Local copies of every repository below: `prior_work/` (see `prior_work/PROVENANCE.md`).

## Bottom line
- **c(PG(2,13)) ∈ {4,5} is open in every source found (re-checked 2026-12-02).** Upper bound 5: Illés–Pisinger
  (1997, 24 points, `results/q13_cap5_illes_pisinger24.txt`, re-verified here) and Blokhuis–Brouwer–Wilbrink
  (2003, 21 points; spectrum recomputed 2026-12-02 from dvgyl's witness: {1:126, 2:36, 4:9, 5:12}, cap 5).
- The most serious attempt is pw/erdosproblemaday-verification: six cubes, three still without a verdict after
  6 h CaDiCaL, 1 h kissat, 40 min CP-SAT (logs end 2026-10-15). Repo synced 2026-12-01 and 2026-12-02, but the
  `1159/` subtree is byte-identical to the 2026-11-29 snapshot (last change fc14c82, 2026-10-25).
- Another failed q=13 attempt: zxl0714/proof-by-gacha (2026-11-14/15), all SAT/PB runs "remain UNKNOWN".
- Symmetric solutions are excluded for many groups (pw `orbitzoo/`, dvgyl's Lean theorem for the Singer subgroup of
  order 3). Solutions with no symmetry remain possible.
- Size range for q=13 (from the literature, not new): Blokhuis 1994 (nontrivial blocking set of PG(2,p) has
  ≥ 3(p+1)/2 points) plus the BBW 2003 classification of minimal blocking sets of size 3(p+1)/2 for p < 41 (Rédei
  type, plus sporadic sets at p=7 and p=13) exclude s = 20, 21 for cap 4: a Rédei-type 21-set has an 8-secant and
  the sporadic 21-set has cap 5. So s ≥ 22; proof-by-gacha states the same ("leaving 22-37"). **Wording confirmed 2026-12-03 from
  a readable source: Blokhuis, ICM 2002 survey, arXiv:math/0304463 (see the fourth pass below).** Not yet cited in ENCODING.md.
- q = 11: c = 4 is Klein's configuration, published by Illés–Pisinger (1997), maybe Béres–Illés (1993). Not new.
  **Open there: the minimum size of a cap-4 blocking set of PG(2,11), 19 ≤ min ≤ 21** (pw README item 6);
  still open in every source found on 2026-12-02.
- q = 17, 19: c ∈ {4,5}, undecided (pw: plain CaDiCaL UNKNOWN at 1,200 s; orbit models infeasible). One unread lead
  for q=17: Hamed's complete (k,4)-arcs of PG(2,17) (2021, 2023); an arc with t0 = 0 would be a cap-4 blocking set.
  Their secant distributions have not been read.
- **The erdosproblems.com forum thread for #1159 still has to be read by hand** (not readable from any session so
  far; a GitHub mirror of it exists and was deliberately not read).

## Source by source
| source | content | consequence |
|---|---|---|
| Klein 1879; Illés & Pisinger, DIKU TR 97-13 (1997) / J. Heuristics 7 (2001) 59–76 | simulated annealing, q ≤ 607; best ρ: 4 for q=7,8,9,11, **5 for q=13** (24 points); posted point files | q=11 known; q=13 ≤ 5 known |
| Béres & Illés, Alk. Mat. Lapok 17 (1993) | greedy ILP values for prime q ≤ 89 (body never opened by anyone; still unconfirmed by any web result 2026-12-02; zbMATH not readable) | possible hidden data, unread |
| Blokhuis, Brouwer & Wilbrink, Adv. Geom. 2003 §5.3 (emis.univie.ac.at/journals/AG/3-5/2003_245.pdf, not readable 2026-12-02) | 21-point blocking set of PG(2,13), cap 5; snippet: "all minimal blocking sets of size 3/2(p+1) in PG(2,p) for p < 41", one new sporadic example for p = 13 | upper bound; with Blokhuis 1994, cap-4 sets of PG(2,13) have s ≥ 22 (to confirm from PDF) |
| Bruen–Fisher 1974; Boros 1988; Illés–Szőnyi–Wettl 1991; Abbott–Liu 1985; Szőnyi parabolas; Ughi 1988 | constructions for q = 3^r, 2^r, p^r (r ≥ 2) | none reach cap 4 at q = 13 |
| Erdős–Silverman–Stein 1983; Heinz1729 (Lean, 2026-11-28, no commits since) | O(log q) bounds, universal constant e | asymptotic |
| 1337isnot1337/solved-conjectures `results/erdos-bounded-blocking-set` (2026-11-26; mission files 2026-12-01) | translation planes, kernel F_{p^d}, d ≥ e+1: blocking set meeting each line in ≤ 1+p^e(p^{e+1}−1)/(p−1) points; "The absolute bound for all finite projective planes remains open"; "Independent proof review is pending" | structural; does not cover prime q (missed on 2026-11-30) |
| Asgarli–Ghioca–Yip, arXiv:2510.15332 v2 (2026-09-30), DCC 94 (2026) no. 10, 217 | unions of curves; "still wide open"; "motivated by a question of Erdős ..." (no v3 as of 2026-12-02) | no small values |
| arXiv:2605.23644 v2 (2026-09-01) | balanced intersection distributions, Θ(q^{3/2}) | not about caps |
| arXiv:2610.28541 (Nagy–Weiner, 2026-10-20) | extremal secant size distributions in projective planes; no mention of Erdős, Silverman–Stein or #1159; formulas for p ≥ 19 only | context only |
| Ball 1996; Daskalov–Wassermann; Hamed thesis (Sussex) | (k,4)-arcs of PG(2,13), max 38–40; 523 arcs, fewest external lines 9 ("This classification method may not produce all sd-inequivalent classes"); (38,4)-arc has 24 external lines | complement viewpoint; seeds; non-exhaustive |
| Braun, arXiv:2106.05908 (2021) | putative (44,5)-arcs in PG(2,11) and (39,4)-arcs in PG(2,13) "would only admit the trivial automorphism group of order 1" | arc size only |
| Daskalov–Contreras, J. Geom. 80 (2004) | new (35;4)-arcs in PG(2,13), nonexistence of (40;4)-arcs | arc size only |
| Hamed & Hirschfeld, Baghdad Sci. J. 18(4) (2021); Hamed, BSJ 20(2) (2023) | complete (k,4)-arcs of PG(2,17), k up to 48; "minimum and the maximum sizes of complete (k,4)-arcs in PG(2,17) are obtained" (sd-inequivalence, not exhaustive) | **unread**: check for an arc with t0 = 0 (would give c(PG(2,17)) = 4) |
| Daskalov–Wassermann table for PG(2,17) (epub.uni-bayreuth.de/3396) | r=4 entry seems 48–52 (garbled snippet) | not readable; q=19 r=4 cell not recovered |
| zxl0714/proof-by-gacha `docs/research-iterations.md` (2026-11-15) | AI-agent log on #1159; q13 SAT/PB trials (20–180 s, CaDiCaL 1.9.5) "remain UNKNOWN ... not reported as exclusion proofs"; BBW excludes sizes 20, 21 "leaving 22-37"; a branch-scoped, unreviewed "pencil-count argument removes sizes 36 and 37" | failed attempt; size remarks to check against gen_cube's s-range (missed on 2026-11-30) |
| plasma-ai/erdos E1159, L27 (last change 2026-10-19) | cap 4 for q=5,7,11; 5 for 23,29; 6 for 31,37,67,79; count bound (unreviewed); q=13,17,19 "pending", no result | no q=13 value |
| arhancanli/quantavane (2026-11-21, no commits since) | exact c for q ≤ 11, 16, order-9 planes; "PG(2,13) and PG(2,17) are not decided here" | no q=13 value |
| pw/erdosproblemaday-verification (1159/ unchanged since 2026-10-25; repo HEAD 49241d1, 2026-12-02) | see bottom line; referee says the six-cube reduction is sound; literature search (2026-10-14) "NOT FOUND" for q=13 | q=13 open; their cubes are a coarser split than ours |
| erdosproblemaday.com/report/1159 | working report of the pw campaign | not readable 2026-12-02; check by hand whether it changed after 2026-11-29 |
| dvgyl/math-and-theory (2026-11-04, no commits since) | Lean: H-invariant (Singer order 3) ⇒ cap ≥ 5 | symmetric case only |
| epoch-research LeanOpenProblems runs (2026-11-05; 1159 runs last changed 2026-09-03) | 4 AI-agent attempts on the full formal problem, all failed | none |
| lefttosolve2/open-math-agents: `proofs/Erdos1159.erdos_1159.R1.H1.lean` (2026-12-02); open PR #145941 (2026-11-30) | R1.H1: Lean transport lemma (Fin version ⇒ general ProjectivePlane); R1.H2, the problem itself, unproved. PR proves R2.H2 via Wanless–Wood; "The approximate blocking step R2.H1 remains open" | formal plumbing / asymptotic; no values |
| grandchallenge/MATH-PROGRAMME editorial 1159.md (2026-10-15) | q=2, 3 exhaustive only; "General C absolute OPEN"; "UNACCEPTED editorial draft" | none |
| formal-conjectures (1159.lean unchanged; issue #1986 closed 2026-09-07), teorth (entry last_update 2026-01-23, status open), rjwalters (Erdos1159Problem.lean "Status: OPEN", unchanged), mathdb, ryantuck, przchojecki ep1159.md (2026-05-10), catalogue imports (Aperturesurvivor etc.) | formal statements, reductions, templates | none. The two sweeps disagree on teorth's formal flag ("unformalized" vs "formalized yes (2026-09-07)"); cosmetic |
| OEIS (5 searches, 2026-12-02) | no sequence for c(PG(2,q)) or minimum cap-k blocking sets | nothing to cite |
| erdosproblems.com/1159 (last edit 2026-04-10) | asymptotic question only; forum thread not readable from here (robots on 2026-11-30, host not resolvable on 2026-12-02); Wayback shows 1 comment (Green's list) | **read the live thread by hand before posting**; mirror (erichou1/erdos-open-problems, 2026-07-11) deliberately not read |

## Searches run on 2026-12-02
GitHub code search: "PG(2,13)" blocking, erdos 1159, "1159" blocking, "(k,4)-arc" "PG(2,13)", "PG(2,17)" blocking,
"PG(2,19)" blocking, erdos1159, Erdos1159, erdos_1159, "Erdos 1159", "Erdős 1159", "c(PG(2,13))", "cap 4" "PG(2,13)",
Illés Pisinger blocking, "shallow blocking", ep1159, "erdos-1159", "PG(2,13)" "1159", "PG(2,11)" "cap-4", Pisinger
"PG(2,13)", "blocking set" "PG(2,13)", "PG(2,11)" blocking minimal "19", cube_q13_c4, "PG(2,17)"/"PG(2,19)" "cap",
Klein "PG(2,11)" blocking, Blokhuis Brouwer Wilbrink "PG(2,13)", "problem 1159" blocking.
GitHub repo search (incl. pushed:>=2026-11-29/30): erdos 1159, erdos-1159, erdos1159, blocking set projective plane,
erdos problems, shallow blocking, "PG(2,13)", projective plane, finite geometry, blocking sets, arcs projective,
1159 in description/readme, Galois plane, kissat blocking. Issue/PR search (updated ≥ 2026-11-29): erdos 1159,
"PG(2,13)", blocking set projective plane, "bounded blocking", Erdos1159. git log/diff since 2026-11-30 on 18 known
repos (pw, plasma-ai, quantavane, dvgyl, Heinz1729, formal-conjectures, teorth, epoch, lefttosolve2, rjwalters,
mathdb, ryantuck, earakely-scale, tavisrudd ×2, 1337isnot1337, eliottcassidy2000, elder-plinius).
Web/arXiv: Erdős 1159 blocking set; at most 4 points PG(2,13); sets of type (1,n); Illés Pisinger; Béres Illés 1993;
blocking arcs; Klein configuration PG(2,11); (k,4)-arc PG(2,13)/17/19 external lines; (n,r)-arc tables r=4
(Ball, Daskalov–Wassermann, Braun, Braun–Kohnert–Wassermann); Hamed (k,4)-arcs; arXiv newest for "blocking set(s)",
"projective plane", Erdos blocking set, (k,n)-arc / multiple blocking; arXiv API abs:"blocking set(s)" (newest
2026-11-29); MathOverflow via web search; OEIS (5 queries).
Not readable on 2026-12-02 (host not resolvable from the session): erdosproblems.com, erdosproblemaday.com,
zbmath.org, web.mat.upc.edu (Ball), epub.uni-bayreuth.de, emis.univie.ac.at (BBW PDF), figshare, OpenAlex,
StackExchange API, math.elte.hu. No archive or mirror was used.
Not done: Google Scholar / MathSciNet / Springer full text, Lean Zulip, cited-by searches for Erdős–Silverman–Stein
and Illés–Pisinger; code search covers default branches only and may lag.

## What would be new (as far as these searches go)
- deciding c(PG(2,13)) (and 17, 19);
- deciding the minimum size of a cap-4 blocking set of PG(2,11) (19, 20 or 21);
- the (k,s) reduction (t4 ≥ 29 four-secants, normalise at a point on the most 4-secants): not in any script or
  report found; the counting itself is elementary, present it as a method.
- **Not new:** s ≥ 22 for cap-4 sets of PG(2,13) (Blokhuis 1994 + BBW 2003, also in proof-by-gacha); s ≥ 19 for
  PG(2,11). Cite them; the gen_cube cases they exclude (q=13 s=20, 21; q=11 s=18) are sanity checks only.
- Before any such claim: read the erdosproblems.com #1159 forum thread and the erdosproblemaday report by hand,
  and read Hamed's PG(2,17) (k,4)-arc tables.

## Fourth pass, 2026-12-03
Readable: arXiv (abstracts and PDFs), GitHub (clone, raw files, REST code search), OEIS. Not reachable (no archive or
mirror used): erdosproblems.com, the Baghdad Science Journal (Hamed), Bayreuth (Daskalov–Wassermann tables), UPC (Ball),
Sussex (Hamed's thesis), EMIS (BBW PDF), Springer, ScienceDirect, zbMATH, Semantic Scholar. Issue and PR search of
other repositories was not possible. Web-search results seen only as snippets are marked as such and not cited.
- **c(PG(2,13)), c(PG(2,17)), c(PG(2,19)): open in every source read.** teorth/erdosproblems @c1515ff
  (`data/problems.yaml`: #1159 open, last update 2026-01-23); FrontierMath Erdős, arXiv:2609.25050 (lists #1159 among
  problems open as of August 2026); pw/erdosproblemaday-verification HEAD e67fea8: `1159/` unchanged; plasma-ai/erdos,
  formal-conjectures, quantavane, dvgyl: no relevant change.
- **Blokhuis, ICM 2002 survey, arXiv:math/0304463 (read):** |B| ≥ 3(p+1)/2 for nontrivial blocking sets of PG(2,p);
  the only non-Rédei examples of that size are a 12-point set in PG(2,7) and the 21-point BBW set in PG(2,13), both
  unique, and none for other primes below 37. So s = 20, 21 for q = 13 are known (the 21-point sets have an 8-secant or
  cap 5). The survey also quotes Erdős's question.
- **Asgarli–Ghioca–Yip, arXiv:2208.13299 (read), Remarks 3.8:** they do not know whether a smooth or irreducible
  blocking plane quartic exists over F_q for q ∈ {11, 13, 16, 17}. The F_q-points of such a quartic would be a cap-4
  blocking set (a line meets a quartic without line components in ≤ 4 points). Thm 1.4: no smooth blocking quartic
  for q ≥ 19. Remark 3.7: no (k,3)-arc is blocking for q ≥ 5 (cap 3 impossible; cite with Bruen–Fisher).
- **Braun, arXiv:2106.05908 (read), §4:** excludes automorphisms of putative (n,r)-arcs of PG(2,11) and PG(2,13) with
  one cyclic subgroup per conjugacy class of PGL(3,q) and an ILP. Same method as our stabilizer result
  (`results/q13_symmetric/`), different objects (arcs of maximal size, (39,4) and up, no "no external line" condition).
  Cite it for the method.
- **zxl0714/proof-by-gacha @961a2a5 (read), `docs/research-iterations.md`:** L672–675 claim that a "pencil-count
  argument" removes sizes 36 and 37 for q = 13 (scoped, unreviewed, no derivation in the log); L2375–2383 and
  L4255–4262 use point types with flag and line-pair equations for q = 13 (one histogram integer- and real-infeasible,
  others feasible; no size exclusion beyond 36, 37). Credit it for the method and for 36, 37.
- **Not found in any source read on 2026-12-03:** the exclusion of s = 22 and s = 35 for q = 13 (so 23 ≤ s ≤ 34);
  the reduction of the PG(2,11) minimum-size question to the single case (5,20); the absence of nontrivial
  stabilizers for cap-4 blocking sets of PG(2,13); the size windows 30..43 (q=17) and 34..47 (q=19).
- **Unread leads (hosts blocked):** Hamed's complete (k,4)-arcs of PG(2,17) (BSJ 2021, 2023; an arc with no external
  line would give c(PG(2,17)) = 4) and his Sussex thesis on (k;4)-arcs of PG(2,13) (non-exhaustive by its own
  account); Iraqi-journal classifications of (k,4)-arcs of PG(2,11) (Mahammad 2009, Fiadh 2017): if one is exhaustive
  and records the number of external lines, it may already settle the PG(2,11) minimum.
- Wording until the owner has read the live erdosproblems.com thread and these papers: "we did not find this in the
  sources we searched (list dated 2026-12-03)", never "new" or "first".

## Fifth pass, 2026-12-04 (Lemmas P and Δ)
Only arXiv was reachable (CWI, UPC, Elsevier, Springer, core.ac.uk, the Iraqi journal hosts: proxy 403).
- **(P1)** = Blokhuis–Brouwer, Bull. LMS 18 (1986) 132–134 (seen through abstract and citations).
- **(P2)/(P3):** the standard derivative device for lacunary polynomials (Blokhuis, ICM 2002, arXiv:math/0304463 §3–4,
  read; Ball 1996, Ball–Blokhuis 1996, Blokhuis–Storme–Szőnyi 1999 on multiple blocking sets, unread). Not found stated.
- **Lemma Δ (iii)–(v):** a variant of the resultant lemma: Weiner, FFA 10 (2004) 390–404, Lemma 3.4; Szőnyi–Weiner,
  Adv. Math. 267 (2014) 381–394; restated in Szőnyi–Weiner, arXiv:1901.09649 (read), Result 2.1 and Remark 2.4, with
  u = G, v = G_X, m = 1, s = n = e. G is Szőnyi's reduced Rédei polynomial.
- **Not found in the sources read:** step (ii) of Δ (squarefreeness from cap 4, minimality and s < 3p+3−2w), the
  resulting inequalities on line spectra, and the minimum 21 for cap-4 blocking sets of PG(2,11).
- **Unread, to check before a paper:** Kiss–Szőnyi, *Finite Geometries* (CRC 2019); Ball, *Finite Geometry and
  Combinatorial Applications* (2015); Ball, "Polynomials in finite geometries" (Surveys in Combinatorics 1999);
  Szőnyi–Weiner, JACO 40 (2014); the Iraqi (k,4)-arc classifications of PG(2,11) listed above.
- Wording: "(P1) is known; (P2), (P3) and step (ii) of Δ were not found in the sources we searched (2026-12-04)".

## Sixth pass, 2026-12-04 (blocking quartics)
- Asgarli–Ghioca–Yip, arXiv:2208.13299 (read): Thm 1.3 (irreducible cubics not blocking, q ≥ 5), Thm 1.4 (smooth
  quartics not blocking, q ≥ 19), Remark 3.8: smooth/irreducible blocking quartics unknown for q ∈ {11,13,16,17},
  "brute force ... infeasible". arXiv:2510.15332 v2 (read): asymptotic, no small-q data.
- arXiv API searches, the 2301.06019 abstract and the 2211.08523 listing: no later answer to Remark 3.8 found.
  Semantic Scholar (citations of 2208.13299) not reachable; journal-only follow-ups cannot be ruled out.
- Wording for results/quartics: "we did not find this answered in the sources we could search (2026-12-04)".

## Seventh pass, 2026-12-05 (research brief v3, `notes/RESEARCH_BRIEF_2026-12-05.md`)
Reading status as recorded in the brief ([read] = primary text read in that sweep; the rest second-hand).
- **Béres–Illés, Alk. Mat. Lapok 17 (1993) 397–411** [read; open access, real-j.mtak.hu/456/1/ALKMAT_17.pdf, PDF
  pp. 405–419]. Pages are 397–411 (the 379 of the earlier entry is wrong). ILP + greedy for primes 7 ≤ q ≤ 89 and
  q = 8, 9, 16. Priority: **cap-4 set in PG(2,8), 18 points (Table 2), 1993**; **cap-5 set in PG(2,13), 30 points
  (Table 3, line-type vector only)**, before Illés–Pisinger's 24; Állítás 2.1 = cap 3 impossible (q ≥ 5); Állítás 2.2 =
  cap-4 size window (credited to E. Boros, 1992). Best caps: 11→5, 13→5, 16→6, 17–23→6, 29–47→7, 53–89→8.
  The "unread" row above is superseded.
- **Fixed characteristic is bounded**: Bruen–Fisher 1974 Thm 12 (q = 3^r, cap 4) [read]; Boros 1988 (p odd: 2p^r points,
  ≤ p+1 per line) and Illés–Szőnyi–Wettl 1991 (q = 2^r: cap 5 / 6) [reported]. q = 13 is the smallest undecided order.
- **plasma-ai/erdos lead `wiki/research/leads/projective_plane_bounded_blocking/_index.md`** (2026-10-16/17,
  unreviewed) [read]: Rédei identity with multiplicities, G_m = ∏(T−c)^{x_{m,c}−1}, near-cube form G_m = U_m³V_m at cap 4
  = the G of Lemma Δ (i); steps (ii)–(v) not there. Must be cited with Szőnyi–Weiner. Also: Singer-orbit witnesses cap 5
  (p = 23, 29), cap 6 (31, 37, 67); Singer-family exhaustion (PG(2,13) cap 4: none, M = 61).
- **Green, 100 open problems, Problem 68** [read]: expects no O(1)-cap blocking sets in PG(2,p), p large prime.
- **Abbott–Liu 1985** (Ars Combin. 20, 217–220) [reported via BI93]: cap < 2h(p)+3 (h = longest run of non-residues).
- Szőnyi 1992 (Combinatorica 12) [abstract]; Ughi 1988, ESS 1983 [reported]; BBW 2003 [read, method + sporadic set];
  Blokhuis ICM 2002 [read]; Alon, blocking partial designs + Conj. 3.2 [read]; Moorhouse plane list [read];
  Bright et al. arXiv 2012.04715 (certified SAT, Lam) [reported].
- **Quantavane 1159** [read]: c = 4 for all four planes of order 9; PG(2,8) "new" claim predated by BI93.
- **Watch list for any announcement**: erdosproblemaday.com/report/1159 (2026-07-29 wave: c ≥ 4, c(PG(2,3^r)) = 4,
  q = 11 open on their side), grandchallenge/MATH-PROGRAMME #2430, teorth/erdosproblems #618 (did not load
  2026-12-05), google-deepmind/formal-conjectures #1986, the Hungarian group (Szőnyi, Weiner, Nagy, Kiss, Somlai, Markó).
- **Checked, no gain** (brief Part II): Ghidelli rich/poor directions, arXiv 1808.07424 Lemma 4, Delsarte/MacWilliams
  dual positivity (all line-type vectors pass at q = 11, 13; `results/counting/delsarte_check.py`), Ball's t-fold
  bound for the complement, Nagy–Weiner secant distributions.
- **Lemma Δ (ii) vs Adriaensen–Szőnyi–Weiner arXiv 2411.19201 v3** (full LaTeX source read 2026-12-05 by a reviewer
  agent, two skeptics concur): related, not contained. Their tools are projection polynomials and degree bounds; no
  squarefreeness, discriminant or resultant; nothing on bounded line intersections. Closest: Cor. on minimal weighted
  n-fold Rédei-type blocking sets (mod-p conclusion, e = 0). Published DCC version not checked.
- Wording unchanged: "not found in the sources we searched (2026-12-05)", never "new" or "first".

## Eighth pass, 2026-12-06 (bookkeeping of the research brief v3, Part I §7–§8 and Part II)
Entries added 2026-12-06 from `notes/RESEARCH_BRIEF_2026-12-05.md`. Nothing was re-read on 2026-12-06: each read
status is copied from the brief (Part I labels; Part II marks "not read in full" and "summary"). Bibliographic data are
only those the brief gives; "not recorded" means the brief gives none. The brief says the DOIs in its Part II links
were resolved against Crossref on 2026-12-05. Part II carries no literal [NEW] mark, so every Part II reference not
already in this file is added below.

**Part I §7–§8 references not yet in this file**
- **Szőnyi 1992, survey, Ratio Mathematica** — status: not read (plasma read p. 102; the Bruen–Fisher, Boros and
  Illés–Szőnyi–Wettl statements in Part I §0 item 3 are reported through it). Title, volume, pages not recorded.
- **Silverman–Stein 1992, IJCGA 2** (O(n³) blocking-set algorithm; World Scientific) — status: not read. Title and
  pages not recorded.

**plasma-ai/erdos research lead (fuller record; the seventh pass has the identity only)**
- `wiki/research/leads/projective_plane_bounded_blocking/_index.md`, github.com/plasma-ai/erdos, created
  2026-10-16/17, **unreviewed** ("author proofs by Plasma AI"); status in the brief: read. Content as recorded there:
  Rédei identity with multiplicities, ∏(T − b + ma) = (T^p − T)·G_m(T), G_m = ∏_c (T − c)^{x_{m,c} − 1},
  deg G_m = |S'| − p, near-cube form G_m = U_m³V_m at cap 4 (= the G of Lemma Δ (i); steps (ii)–(v) not there);
  exact Singer-orbit witnesses cap 4 (p = 5, 7, 11), cap 5 (p = 23, 29), cap 6 (p = 31, 37, 67); exhaustive within
  Singer-orbit families: PG(2,13) cap 4 none (M = 61), PG(2,37), PG(2,47) cap 5 none, PG(2,61), PG(2,67) (M = 93)
  cap 6 none; single-orbit scan p ≤ 2000 (bounded caps only for (p,m) = (7,3), (13,3), (37,7), (67,21), (79,21),
  (83,19), (283,73)); first-moment heuristic (≈ 23, 70, 168, 360 for C = 5..8; explicitly not a bound); Singer-orbit
  reduction to covering Z/M by translates of one histogram; pencil identity, variance identity, modular lemma (m = 3 at
  q = 13); curve reduction (pencil count; bounded-cap sets have ≥ q − O(√q) points off any bounded union of lines and
  conics) and the unproved positive-proportion extraction premise for a negative answer. Cite in the paper with
  Szőnyi–Weiner for the G_m identity (done in `drafts/paper_section7_corrections.patch`, not applied).

**Part II references (brief, second session 2026-12-05)**
| ref | data given in the brief | status (as in the brief) | use |
|---|---|---|---|
| Kiss–Somlai 2024 | doi 10.1007/s10623-024-01404-y | not read in full | L01: only for sets of size divisible by p |
| arXiv 2609.21779 | authors not recorded | not read in full | L01, same remark |
| arXiv 2609.40023 | authors not recorded | not read in full | L01, same remark |
| Braun–Kohnert–Wassermann 2005 | doi 10.2140/iig.2005.1.133 | not read in full | L04: prescribed-automorphism ILP |
| Braun, arXiv 1808.02702 | — | not read in full | L04; also Part I §4 (ILP with prescribed automorphisms) |
| Bachoc–Passuello–Vallentin, SDP bounds for projective codes | arXiv 1205.6406 | not read in full | L06, low priority |
| arXiv 2512.24689 | quotes Ball's t-fold bound (≥ tq + √(tq) + 1, no line) | not recorded | L07, checked, no gain |
| Bishnoi–Mattheus–Schillewaert 2018 | doi 10.37236/7810 | not read in full | L07, goes the wrong way |
| Blokhuis–Markó–Szőnyi–Weiner | arXiv 2610.41357 | summary | L09, context; natural expert readers for Lemma Δ |
| Ball–Blokhuis–Mazzocca 1997 | doi 10.1007/BF01196129 | not read in full (mark in L23) | L12, L23: no maximal arcs in PG(2,q), q odd |
| Ball–Blokhuis, "easier proof", Proc. AMS 1998 | year and journal only | not read in full | L23 |
| arXiv 2403.03189 | 2-(52,4,1) designs as maximal arcs in order-16 planes | not read in full | L12 |
| Marcugini–Milani–Pambianco | arXiv 1005.3412 (complete 15-arc in PG(2,13)) | not read in full | L13: seeds only |
| Glock–Joos–Kim–Kühn–Lichev 2023 | doi 10.1137/1.9781611977554.ch115 | not recorded | L14: does not apply directly |
| Kahn 1992, random lines in a projective plane | doi 10.1007/BF01305234 | not read in full | L14 |
| Kahn 1994, n(r) = O(r) | doi 10.1090/S0894-0347-1994-1224593-5 | not read in full | L14: template for o(log q) |
| Barát | arXiv 2011.04444 | not read in full | L14 |
| Bucić–Jain–Sivashankar | arXiv 2503.14918 | not read in full | L14 |
| arXiv 2606.24878 (2026, part formalised in Lean) | authors not recorded | not read in full | L14 |
| Spencer 1985, projective-plane discrepancy | doi 10.1090/S0002-9947-1985-0784009-0 | not recorded | L15 |
| Burgess 1957 | doi 10.1112/S0025579300001157 | not recorded | L17: h(p) ≤ p^{1/4+o(1)} |
| arXiv 1311.7016 | quotes Graham–Ringrose (h(p) ≥ c log p log log log p i.o.) | not read in full | L17 |
| Chatzidakis–van den Dries–Macintyre, Crelle 427 (1992) | pages not recorded | not read in full | L18 |
| Kowalski | arXiv math/0504316 | not read in full | L18, quantitative version |
| "A Szemerédi–Trotter theorem in arbitrary fields" (2026) | arXiv 2609.27023 | not read in full | L20, likely weak |
| Alon–Tarsi 1989 | doi 10.1007/BF02125351 | not read in full | L22 |
| Nagy–Pach, JEMS 2025 | arXiv 2107.03956 | not read in full | L22 |
| Jafari (2026) | arXiv 2608.23647 | not read in full (L22); abstract and theorem list read (L31) | L31: checked, no direct use |
| Bruen 1971 | doi 10.1137/0121041 | not recorded | L25: size floor |

**Data the brief adds to references already in this file** (status as in the brief)
- Béres–Illés 1993: open question stated there (minimal blocking sets of PG(2,p) larger than ~ p log p?); Table 1
  lists Abbott–Liu AL2 values (p = 13: B(11); 17: B(7); 29, 37: B(9)); CPLEX failed at q = 7–17 in 1993 (Part I §5).
- Abbott–Liu 1985, Ars Combin. 20, 217–220: AL1 (constant c > 2/log 2 in ESS for odd q = p^k, k odd) and AL2
  (cap < 2h(p)+3) — "reported in BI93, read there" (Part I §3); "not read" in the §8 table.
- Szőnyi 1992, Combinatorica 12, 227–235, doi 10.1007/BF01204725 — abstract only.
- Illés–Pisinger 2001, doi 10.1023/A:1026517829321 — abstract + refs only (paywall).
- Bruen–Fisher 1974: msp.org/pjm/1974/53-1/pjm-v53-n1-p06-p.pdf, doi 10.2140/pjm.1974.53.73 — read; Thm 1
  (dual of the secants of a complete k-arc: C(k,2) points, ≤ k − 1 per line) as a seed family.
- BBW 2003: emis.univie.ac.at/journals/AG/3-5/2003_245.pdf — read (method + sporadic set).
- Blokhuis 1994: doi 10.1007/BF01305953.
- Asgarli–Ghioca–Yip 2026: doi 10.1007/s10623-026-01958-z; Question 5.4 (sharp constant; gcd(d, q−1) = 1 open) — summary.
- Ghidelli, "On rich and poor directions determined by a subset of a finite plane", arXiv 1903.03881 — abstract read.
- Green, 100 open problems: people.maths.ox.ac.uk/greenbj/papers/open-problems.pdf — read (#68).
- Alon, blocking partial designs: web.math.princeton.edu/~nalon/PDFS/remark191.pdf — read (#664 answered negatively;
  Conjecture 3.2).
- Moorhouse's list of known planes of order < 34: https://www.ericmoorhouse.org/pub/planes/ — read (4 planes of order
  9, 22 of order 16, 193 of order 25, 13 of order 27).
- Ball's (n,r)-arc tables: https://web.mat.upc.edu/simeon.michael.ball/codebounds.html — status not recorded.
- Daskalov–Jiménez Contreras, J. Geom. 80 (2004): (40,4)-arcs in PG(2,13) excluded; Braun arXiv 2106.05908: a (39,4)-arc
  would be rigid; m₄(2,13) ∈ {38, 39}.
- Heinz1729/erdos1159-shallow-blocking and 1337isnot1337/solved-conjectures — README read.
- erdosproblems.com/1159 forum thread: Part I §1 records it as "[read via browser]": one comment (Zach Hunter,
  1 Feb 2026, pointing to Green's list, Problem 68); posting suspended. Who read it and when is not stated; the
  earlier "still has to be read by hand" note above is not cleared by this entry.

**Searches recorded in the brief**
- Tao's AI-contributions wiki: no entry for #1159 or #664 (checked 2026-12-05).
- L32 (2026-12-05): web search for definable / pseudofinite-field statements about blocking sets found nothing; not a
  proof of absence.

**Named in the brief without bibliographic data (no entry made):** Entin (Chebotarev), Voloch (arcs), Lovett–Meka,
Srinivasan, Balogh–Samotij, Balogh–Solymosi, Graham–Ringrose (via arXiv 1311.7016), Szőnyi 1997 (1 mod p; Part I §3).
Wording unchanged: "not found in the sources we searched", never "new" or "first".

## 2026-12-10: pre-emption found by the wave-10 status check

- **Wave 1, lead C01 (AGY Question 5.4, gcd(d,q−1) = 1, m(q,d) = Θ_d(log q)) is known.** Published on 2026-11-26 in
  the GitHub repository 1337isnot1337/solved-conjectures (results/asgarli-ghioca-yip-blocking-pencil: written proof,
  independent review, Lean formalisation of the pencil theorem); the same result is in Heinz1729/monomial-blocking-curves
  (2026-11-25/26). Their REFLEXIVE.md also gives the effective form of AGY Thm 1.3 for unions of curves of bounded
  degree (characteristic larger than the degrees), which the repo uses in W9-construct L5 and B05 next steps: cite it.
  C01 is withdrawn as a claim; only its explicit constants might differ and are not claimed.
- erdosproblems.com/1159 read on 2026-12-10: open, no proof claims, one forum comment (pointer to Green's problem 68).
- Illés–Pisinger (2001 table) and Gács–Szőnyi (DCC 2008) still not read: novelty of the repo's c(PG(2,p)) upper bounds
  for p ≥ 31 is unknown.

## 2026-12-10: Nie 2026 (found by the wave-13 rigidity lead)

- J. Nie, "Block Designs with Large Transversal–Block Intersections", arXiv:2609.07736 (Sept 2026), Theorem 1.2: for a uniformly random half R of the points of PG(2,q), whp every transversal of {ℓ∩R} meets some block in ≥ log n/(100 log log n) points. This settles the Er81 design version of #664 negatively (blocks of size > 0.6√n) and the cap form of Alon's random-deletion conjecture at ρ = 1/2. It does **not** settle the size form: Nie §4 quotes Alon's Conjecture 4.7 (*Problems and Results in Extremal Combinatorics V*; whp every transversal B of R has |B|/q ≥ f(q) → ∞, maybe f = Ω(log q)) and states "This conjecture remains open" (TeX source re-read in wave 30, W30-lit-typeset). The wave-1 E02 memo states Alon's Conj. 3.2 (remark191) in this size form, τ(R_{1/2})/q → ∞, so Conj. 3.2 in that form is open too. Precise form of Thm 1.2 (Nie's k-arcs have < k points per line): for k = ⌈log q/(40 log log q)⌉, whp no k-arc of R is a transversal. Method: containers for k-arcs plus Janson.
- Consequence for the dossier: 01 §1 ("Er81 design version: open"), E01/E02 and the wave-12 memo framing ("needs a rigidity bound") are out of date. #1159 itself (full planes) is not affected.
- Wave 13 memo (notes/research/2026-12-10_wave13_rigid_kestenband): an any-plane / small-deletion variant (Theorem B) that is a routine corollary of Nie's method; not claimed as new.

## 2026-12-12: waves 36–37 (citation graph of Illés–Pisinger, keyword sweep)

Sources: `notes/research/2026-12-12_wave36_cites_ip/` and `notes/research/2026-12-12_wave36_keyword_sweep/` (both
independently checked, check.md; nothing status-changing). Reading status: [rev] = zbMATH review, [abs] = abstract,
[meta] = metadata only.
- **Boros 1988, *PG(2,p^s), p>2 has property B(p+2)*, Ars Combin. 25, 111–113 (zbMATH; citing papers give 111–114),
  Zbl 0646.51015** [rev]: **confirmed**. For odd p, PG(2,p^e) has a 2p^e-point blocking set with ≤ p+1 points per line
  ({y = x^p} ∪ {y = t x^p} ∪ point at infinity of the y-axis, N(t) ∉ {0,1}), so c(PG(2,p^e)) ≤ p+1. Supersedes the
  "[reported]" status in the seventh pass.
- **Abbott–Liu, property B(s)** [rev]: Ars Combin. 20 (1985) 217–220, Zbl 0597.05017 (review: c > 2/log 2 "for the
  planes over a finite field of odd order"; the "q = p^k, k odd" wording above is from BI93, unresolved without the
  paper); general property B(s): Ars Combin. 7 (1979) 255–260; Discrete Math. 37 (1981) 135–141; Combinatorica 7 (1987)
  215–219; Ars Combin. 26 (1988) 59–68 (m(n,4) ≤ 33; ≤ 29 for n ≥ 48); also Can. Math. Bull. 23 (1980) 429–435
  (property B).
- **Botteldoorn–Coolsaet–Fack** [abs/rev]: PG(2,9), complete classification of minimal blocking sets (15,429,238 up to
  PΓL), J. Geom. 115 (2024) paper 4, doi 10.1007/s00022-023-00702-5; PG(2,11), all minimal blocking sets with
  nontrivial automorphism group, J. Combin. Des. 33 (2025) 388–398, doi 10.1002/jcd.21995. No line caps stated; the data
  would give c for q ≤ 9 and a symmetric-set cross-check at q = 11.
- **Biliotti–Francot** [rev]: *Parameters for sets of type (m,n) in projective planes of prime power order*, JCTA 86
  (1999) 395–400, doi 10.1006/jcta.1998.2935, Zbl 0935.51005 (finitely many non-standard (m,n,q) for fixed m; list for
  m ≤ 1000); *Blocking sets of type (1,k) in a finite projective plane*, Geom. Dedicata 79 (2000) 121–141,
  doi 10.1023/A:1005169032357, Zbl 0948.51009. With Tallini, J. Geom. 29 (1987) 191–199 (primary source for wave-33
  Prop. C).
- **Batten–Dover** [abs+rev]: *Blocking semiovals of type (1,m+1,n+1)*, SIAM J. Discrete Math. 14 (2001) 446–457,
  doi 10.1137/S0895480100338002, Zbl 1004.51013 (the triangle when q²+q+1 is prime or 3·prime; almost all q ≤ 1024).
- Illés–Pisinger 2001 (J. Heuristics 7, 59–76): still unreadable; exactly 2 citers (Szőnyi–Gács–Weiner 2003,
  Gács–Szőnyi 2008). No paper found states c(PG(2,13)) ≥ 5 ("not found in the sources searched").
- **Watch list (citation only; unrefereed Zenodo deposits by Yi Yu, 2026, not read in full):**
  doi 10.5281/zenodo.24803087 (translation planes from d-dim spreads, block-design variant of #664; abstract says the
  universal bound for unrestricted planes remains open); doi 10.5281/zenodo.24803080 (punctured completions of
  translation planes); doi 10.5281/zenodo.24732985 (punctured André planes); doi 10.5281/zenodo.24762576 (*Partial
  results on Erdős problems, Part V (1056–1209)*; whether #1159 is covered is unknown).

## 2026-12-13: wave 41 (open-access hunt; forward citations of Boros 1988)

Sources: `notes/research/2026-12-12_wave41_oa_hunt/` and `notes/research/2026-12-12_wave41_forward_boros/` (both
independently checked, check.md; nothing status-changing). Citations only; no new full text was read for the c(Π)
papers.
- **Blokhuis, *Blocking sets in projective and affine planes*, notes for the intensive course, Ghent, April 14–24,
  1998, 19 pp. (cage.ugent.be/geometry/notes/intensive1998/blo.ps)** [read outside the repo, not stored]: survey of
  blocking-set sizes, Rédei type, the spectrum, and complements of t-fold blocking sets as (n,k)-arcs. "Erdős" occurs
  only in a reference title; no Erdős–Silverman–Stein, no "covering number"; cites Illés–Szőnyi–Wettl 1991 only for
  PG(2,9) spectrum constructions and strong representative systems. Weak negative evidence on the 1998 status of the
  question.
- **CiteSeerX record 10.1.1.11.6355** [meta]: listed by OpenAlex as a submitted-version location of Illés–Pisinger 2001
  (J. Heuristics 7, 59–76). Plausibly the DIKU technical report 97-13, but UNVERIFIED (no title or report number in the
  record; host not reachable from here). The most promising route to the IP01 table.

## 2026-12-13: waves 42–44 (related Sylvester–Gallai literature)

Citations only (titles and abstracts checked on arXiv; full texts not read or stored). Related to the (x, x^p) /
linearised Sylvester–Gallai families met in the wave-44 SG-core lead and the characteristic-3 cubic sets of wave 42;
neither paper addresses bounded-load blocking sets or c(Π).
- **X. Roulleau, *The cuspidal cubic and line arrangements with only triple points*, arXiv:2412.19334**: line
  arrangements with only triple points attached to the cuspidal cubic in small characteristic; relevant as a
  characteristic-p source of Sylvester–Gallai-free configurations of the (x, x^p) type.
- **L. Kühne, T. Szemberg, H. Tutaj-Gasińska, *Line arrangements with many triple points*, arXiv:2401.14766**:
  arrangements with many triple points, including finite-field examples; relevant as a comparison family for
  SG-free / triple-point-rich sets in positive characteristic.

## 2026-12-13: wave 55 (exact small-q values used by the W55-D3 review)

- **M. Braun, arXiv:1808.02702, Table 1** [table consulted]: exact m_r(2,q) (largest (n,r)-arcs) for q ≤ 9, hence exact t-fold blocking numbers m₃(5, 7, 8, 9) = 20, 28, 31, 36 by complementation; these force every D3 / σ₃ verdict at q ≤ 9 (W55-D3 review); see also the Part II row above.

## 2026-12-15: literature sweep (is #1159 solved anywhere, or nearly?)

Answer: **not found** (a search result, not a proof of absence). Searches run: the exact problem wording; "property
B" for projective planes; follow-ups of Erdős–Silverman–Stein; "blocking set" with bounded line intersections on arXiv
2025–2026; sets of type (1,n) / class [1,...] in PG(2,p); Szőnyi surveys and open-problem lists; transversal and
log-lower-bound results for lines; "Erdős problem 1159 solved / resolved / disproved"; Zenodo; result lists of the
open-problem agents (Bolzano, ProofCouncil, QED). Not done: forward citations of ESS83 in MathSciNet / zbMATH, the
Hungarian literature beyond Béres–Illés 1993, finite-geometry conference abstracts of 2026.

Status statements (re-checked):
- erdosproblems.com/1159: open; page last edited 10 April 2026; no partial or full solution claimed in the comments.
- Asgarli–Ghioca–Yip, published version, Des. Codes Cryptogr. (2026), doi 10.1007/s10623-026-01958-z: "Erdős'
  question is still wide open" (same wording as v2, row above).

**Cross-link found while sweeping (W33 target m_4(p), wave 33 `nie_adapt` memo):** the C = 4 moment window is
[2q + 2.5 ∓ √(24q+9)/2]; its top is 32.76, 37.46, 46.71, 51.28, 60.34, 73.78, 78.22 at q = 11, 13, 17, 19, 23, 29, 31.
The W33 memo calls m_4(p) ≥ top "open" and quotes a quick search (34 at p = 13, 42 at p = 17). The arc literature
already in this file (row "Ball 1996; Daskalov–Wassermann; Hamed thesis" and the Hamed–Hirschfeld row) gives more:
- q = 13: a (38,4)-arc exists, so m_4(13) ≥ 38 > 37.46: the condition **holds at q = 13**.
- q = 17: Hamed & Hirschfeld, *A complete (48,4)-arc in the projective plane over the field of order seventeen*,
  Baghdad Sci. J. 18(4) (2021) 1238–1248 (bsj.uobaghdad.edu.iq/home/vol18/iss4/21) [title and abstract read; the
  48 points are listed in the paper as triples over GF(17), with a point table numbered 1–307; some table rows are
  garbled in the extracted text]. This gives m_4(17) ≥ 48 > 46.71, so the condition **holds at q = 17** once the
  listed arc is re-checked by an independent program (load ≤ 4 on all 307 lines).
- q = 11: Ball 1996, Table 3, gives 31 ≤ m_4(2,11) ≤ 34 against a top of 32.76: undecided.
- q ≥ 19: no value found. The asymptotic question (constructions of (k,4)-arcs of size 2q + c√q at every prime) is
  the remaining part of the W33 target. This closes one obstruction in the container route only; W33 Thm 3.1 and
  Prop. 2.1 still make any leaf certificate equivalent to NO_C.

New citations (titles and abstracts checked; full texts not read unless marked):
- **S. Ball, *Multiple blocking sets and arcs in finite planes*, J. London Math. Soc. 54 (1996) 581–593**
  [manuscript read for Table 3 and Thm 4.2]: Table 3 gives m_n(2,q) for q ≤ 13, e.g. m_4(2,11) ∈ [31,34],
  m_4(2,13) ∈ [34,40], m_5(2,13) ∈ [46,53] (later work raised m_4(2,13) to ≥ 38, row above). Thm 4.2: a t-fold
  blocking set of PG(2,p), p > 3 prime, has |B| ≥ (t + 1/2)(p + 1) if t < p/2.
- **N. Alon, G. Kalai, J. Matoušek, R. Meshulam, *Transversal numbers for hypergraphs arising in geometry*
  (manuscript dated 21 May 2001; journal version Adv. Appl. Math. 29 (2002), recalled, not verified)**, §7: random
  "half lines" (each point of a line kept with probability 1/2) in a projective plane of order p have no transversal
  of fewer than 0.1 p log p points. Same random-deletion mechanism as Alon (#664) and Nie; no statement on sets
  meeting every line boundedly.
- **Yi Yu, Zenodo record 10.5281/zenodo.24732986 (1 Dec 2026)**: same deposit as the watch-list entry
  24732985 (punctured André planes). Its page states the proof was produced and checked by automated pipelines, not
  formalized, no human peer review; no claim about PG(2,p).
- arXiv:2409.14213, *Avoiding secants of given size in finite projective planes* (polynomial method on secant sizes;
  context).
- arXiv:2610.30503, *The linearity conjecture* (small minimal blocking sets; claims a binary case; context only).
- arXiv:1504.06748, *On bisecants of Rédei type blocking sets and applications* (context).
- arXiv:2507.05037, *Generalizing blocking semiovals in finite projective planes* (r∞-property; context).
- arXiv:2201.08521, *The characterization of cones as pointsets with 3 intersection numbers* (sets of type
  (1, √q+1): square q only).
- DIMACS/DIMATIA/Rényi working group on algebraic and geometric methods (archive.dimacs.rutgers.edu/Workshops/
  Algebraic): states Erdős's question as open in its agenda (historical).
- Online tables of large (n,r)-arcs in PG(2,q), Braun–Kohnert–Wassermann (algorithm.uni-bayreuth.de, Coding
  Theory / PG_arc_table): source for m_4(p) lower bounds at p ≥ 19 (not reachable from here; redirect loop).

## 2026-12-15: scan of 1337isnot1337/solved-conjectures (commit 7ab4f7d)
Full notes: `notes/research/2026-12-15_solved_conjectures_scan/memo.md`. Nothing on c(PG(2,p)) for primes, PG(2,13)
or the C = 4 window. New leads, all unrefereed at the source: L1 `erdos-901-property-b/CODEGREES.md` (deletion core
with internal codegrees + Cherkashin–Kozik random-order colouring: a proved "few objects ⇒ structured core" step,
the shape of S\*); L3 `erdos-block-size-multiplicity` (line-size distributions in PG(2,p): `prime-planes.md`,
stability of quadratic layers `quadratic-subsets.md`). Formalisation plan for c(PG(2,13)) ≤ 5 on their Lean
definitions in the memo.
Deeper pass (same day, memo section "Deeper pass"): their research notes `TWISTS.md` (semilinear spreads, bounded
caps uniform in n) and `ANDRE.md` (criterion for Frobenius-graph constructions in André planes), and the result they
cite, Heinz1729 *Cross-repair* Appendix D (André planes over a fixed base field of size q ≥ 3: cap q + 1), are new
here; all are fixed-characteristic YES statements, none touches prime order. Leads L1 and L3 were screened: L1 does not
transfer (lines form a linear system, and Alon/Nie linear systems already need Θ(log) caps), L3 repeats the second
moment and Lewko (BARRIERS_INDEX row 29).

## 2026-12-15 (evening): literature crawl on the blocking points, and a correction
**Correction to the "Cross-link" paragraph of the 2026-12-15 sweep above:** it duplicates wave 38
(`2026-12-12_wave38_m4_upper_half`, TRIED_LOG W38-m4-upper-half), which already compared Braun's m_4 records with the
window (records ≥ the top for 7 ≤ p ≤ 23; 70 < 71 at p = 29; 75 = 75 at p = 31), proved m_4(p) ≥ 2p+3 for odd p
(Prop. K) and closed the m_4 question as a route (NO-GO: arc sizes alone remove no size from the upper half). The
q = 13 / 17 statements there are consistent with W38; nothing new follows from them.

Searches (web, 2026-12-15 evening): arcs that are blocking sets / (k,n)-arcs without external lines; large (k,4)-arcs
in PG(2,q), q prime; sets with few intersection numbers or of class [1,n] in PG(2,p); stability of blocking sets of
size between 3(p+1)/2 and 2p; unions of conics as (k,n)-arcs; lower-bound tables for m_r(2,q). Already here: Ball 1996,
Ball–Hirschfeld 2005, Braun 1808.02702 / 2106.05908, Héger–Nagy 2409.14213, Szőnyi–Weiner, Csajbók 1504.06748,
2208.13299 (AGY curves), 2610.28541, Voloch, semiovals 2507.05037. New, all context only (none gives a
"bounded loads ⇒ structure" step or anything specific to prime order and caps 4..C):
- J. M. Dover, *Untouchable sets of size 2q ± 1 in PG(2,q)*, arXiv:2505.08551 (no 1-secants; constructions from
  pencils of conics for q even and for q ≡ 3 mod 4; answers a question of Héger–Nagy). Conic-pencil constructions
  of size ≈ 2q, comparable to W38 Prop. K.
- N. Durante, *On sets with few intersection numbers in finite projective and affine spaces*, Electron. J. Combin.
  21(4) (2014) #P4.13: sets of class [0,1,m]-type with one proper intersection number are subspaces or (q even)
  maximal arcs; for odd prime q only subspaces.
- S. Innamorati, *Symmetric point sets with few intersection numbers in PG(r,q)*, Symmetry 17 (2025) 179:
  transitive sets with few intersection numbers via group actions (context for the Singer/torus-invariant strategy).
- S. Alabdullah, J. W. P. Hirschfeld, *A new lower bound for the smallest complete (k,n)-arc in PG(2,q)*,
  Des. Codes Cryptogr. (2019), doi 10.1007/s10623-018-00592-8 (Thm 1.8 summarises known m_n(2,q)).
- Balister–Bollobás–Füredi–Thompson, odd-secants of (q+2)-sets (cited through Csajbók 1504.06748; not read).

## 2026-12-15 (late): second crawl, other angles
Angles searched (web), with the repository entry that already covers each:
- new activity on #1159 (GitHub, erdosproblems, formal-conjectures #1986, teorth #618, erdosproblemaday): nothing new
  since the last status check; quantavane-lean-records has a Lean-checked cap-4 set for PG(2,16) (already listed);
- conflict-free / rainbow-free / balanced colourings of PG(2,q): Blokhuis–Markó–Szőnyi–Weiner arXiv:2610.41357
  (already here); **new:** G. Bacsó, T. Héger, T. Szőnyi, *The 2-blocking number and the upper chromatic number of
  PG(2,q)* (heger.web.elte.hu/publ/ucn2blFIN.pdf), and the balanced upper chromatic number of PG(2,q)
  (real.mtak.hu/134900): line-intersection counts read as root multiplicities of the Rédei-type polynomial H(B,m),
  the same device as the Rédei/lacunary entries here (BARRIERS_INDEX); context only;
- load-vector / inverse-incidence-matrix formulation (x = (Aᵀy − (Σy/(q+1))·1)/q): TRIED_LOG Lovett–Meka entry, T3;
- Nullstellensatz on ∏_{j=1}^{C}(L_ℓ(x) − j): Héger–Nagy 2409.14213 (needs C ≥ q), BARRIERS_INDEX;
- definable / o-minimal sets, char-0 limit (question Q), SDP / flag-type relaxations: W1-A01-defin, W20/W21, wave 33;
- Segre lemma of tangents and generalisations: W14-segre-glt;
- (k,n)-arcs, multiple blocking sets, stability of small blocking sets: W38, Szőnyi–Weiner rows.
Conclusion recorded: the literature found contains no "bounded loads ⇒ structure" step for prime planes; further web
search has low expected yield. Human expertise (finite-geometry group, Budapest; S. Ball) is the remaining source.

## 2026-12-15 (evening): teorth/erdosproblems and Erdosproblems-llm-hunter re-checked
- teorth/erdosproblems (data/problems.yaml, shallow clone of default branch): #1159 still `open`, last_update 2026-01-23,
  formalized (statement) 2026-09-07, 1 forum post, no comments field. No script for #1159; the repo's scripts are
  per-problem certificate checkers (e.g. lower_bound_certificates.py from issue #473), a model for a future
  certificate PR once the PG(2,13) result is public. Research updates go to the problem page via Thomas Bloom
  (CONTRIBUTING.md), table edits via PR on data/problems.yaml.
- Formal statement (formal-conjectures ErdosProblems/1159.lean): ∃ C > 1 for every finite projective plane
  (Mathlib projective-plane structure); proof `sorry`. A NO answer needs one family of planes with unbounded c.
- mehmetmars7/Erdosproblems-llm-hunter: one record, GPT 6 Astra Ultra "partial attempt" (attacks/open_problems/erdos/
  GPT_6_Astra_Ultra/1159.tex): moment identities, C = 2 excluded, O(log q) by random sampling, PG(2,2) enumeration.
  All classical (Erdős–Silverman–Stein level); nothing new for this repository. (Its top_problems/definitions/1159.tex
  is an unrelated catalogue entry, the Gauss circle problem.)
