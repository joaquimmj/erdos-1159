# Wave 36, keyword sweep over zbMATH Open, OpenAlex and Semantic Scholar (W36-keyword-sweep)

Status: research memo, reviewed (check.md); no status-changing item, the six corrections of check.md are applied below (marked "(corrected after check)").

Date: 2026-12-12. Direction: literature. Question: which published papers prove anything about the least maximum
line intersection of a blocking set (c(Π), the "covering number" of Béres–Illés and Illés–Pisinger), in any plane
and of any order? Only additions to PRIOR_ART.md, the wave-25 and wave-30 literature memos and the wave-33 memo
are reported.

Read status of each claim: **[rev]** = zbMATH review read; **[abs]** = abstract read (OpenAlex, Crossref or
Semantic Scholar); **[meta]** = bibliographic data or reference list only. No full text was read in this wave.
Springer, Wiley and Elsevier landing pages were not readable from here (Springer answers with a browser check).

## 0. Summary

* **No paper found in the three indexes proves a lower bound c(Π) ≥ 5 for any plane, and none determines c(Π)
  for an order not already in the repo's table.** The positive literature on c(Π) is ESS 1983 (O(log q), all
  planes), Abbott–Liu 1985 (constant), Boros 1988 (p+1 in PG(2,p^e), p odd), Béres–Illés 1993 and
  Illés–Pisinger 2001 (computed upper bounds). All of these are already in the repo. The lower-bound side holds
  only **class results**. Each says that a set of a special shape cannot have bounded cap, or exists only for
  finitely many orders. Four are new to the repo (§2).
* **The term "covering number of finite projective planes" (Béres–Illés's and Illés–Pisinger's name for c(Π))
  is used only by those two papers.** As a zbMATH keyword it occurs once (Illés–Pisinger). As free text with
  51E21/51E15/05B25 it finds 8 documents. Besides Illés–Pisinger these are other notions: hypergraph τ
  (Füredi 2001, Barát 2021), the fractional covering number (Blokhuis–Storme–Szőnyi 2019), lattices, and the
  "covering number of −S by lines" of Kiss–Malnič–Marušič 1999. With "projective plane" it also finds
  Béres–Illés and Ryser-type papers. Illés–Pisinger has exactly
  **two** citing works: OpenAlex and Semantic Scholar agree, Crossref counts 1, and a single zbMATH web page view
  counts 1. They are Szőnyi–Gács–Weiner 2003 and Gács–Szőnyi 2008, both surveys. Neither review mentions a new
  value. So the published table stops at Illés–Pisinger's upper bounds (with BBW 2003 for q = 13), and no
  publication states c(PG(2,13)) = 5 or c(PG(2,13)) ≥ 5. [meta + rev]
* **Single most important finding:** the arithmetic of two-valued (1,n)-sets, which wave 33 (Proposition C) did
  by hand for p ≤ 47, r ≤ 14, is a published theorem. Tallini 1987 gives the parametrisation. Biliotti–Francot
  (JCTA 1999) prove that for fixed m only finitely many non-standard parameter triples (m,n,q) with q a prime
  power exist, and list them all for m ≤ 1000 [rev]. (Corrected after check:) the primary source for
  Proposition C is Tallini 1987: Tallini–Scafati gives (n−1) | q, so q = p^{r−e}(n−1), and Tallini's statement
  "m = 1 and q = p^k(n−1) ⇒ Baer subplane or unital" covers Prop. C for all p and r (exact hypotheses need the
  paper); Biliotti–Francot 1999 is supporting (finiteness for fixed m). For #1159 this closes the "type (1,n)" route in general: apart from the Baer and unital parameters
  (n = √q+1, unbounded), two-valued bounded-cap blocking sets can exist only in finitely many prime-power planes.

## 1. Method

* zbMATH Open API, 43 queries (MSC 51E21 / 51E15 / 05B25 combined with free text). Note: a query that *starts*
  with `cc:` returns nothing, so the classification goes last. "No results" comes back as HTTP 404, and
  `scripts/sweep.py` handles both. Reviews: 160 hits pass the keyword filter.
* OpenAlex, 25 full-text searches (50 hits each) plus `filter=cites:` for Illés–Pisinger, Béres–Illés, ESS,
  Illés–Szőnyi–Wettl, Szőnyi 1992, Tallini 1987, Biliotti–Korchmáros and Biliotti–Francot 2000.
* Semantic Scholar, 15 searches planned. The unauthenticated API answered HTTP 429 to most calls. Only 3 queries
  returned saved data; the rest were empty after retries or never ran (`data/s2_status.json`). The record and
  citations of Illés–Pisinger by DOI were obtained. Semantic Scholar's corpus overlaps OpenAlex's, so the gap is
  mostly one of ranking, not coverage. Still, **the Semantic Scholar leg of the sweep is incomplete.**
* Crossref: records and reference lists of Illés–Pisinger, Gács–Szőnyi 2008, Batten–Dover 2001.
* Merged and deduplicated by DOI / Zbl number / normalised title: `scripts/extract.py`, output
  `data/candidates.json` (metadata only). Curated records with claims and read status: `data/key_papers.json`.
* Not done: zbMATH web forward citations beyond the single Illés–Pisinger page (the web interface refuses scripted
  access), MathSciNet, Google Scholar, any full text.

## 2. Papers that prove something about bounded line intersections of blocking sets

Already in the repo (re-checked here, exact statements from reviews):

| paper | exact claim | source |
|---|---|---|
| Erdős–Silverman–Stein, Ars Combin. 15 (1983) 247–259, Zbl 0521.05004 | every projective plane of order n has a blocking set with at most c log n points on a line (random choice); the paper also discusses a less efficient explicit example | [rev] |
| Abbott–Liu, *Property B(s) and projective planes*, Ars Combin. 20 (1985) 217–220, Zbl 0597.05017 | ESS needs c > 2e; for planes over a finite field **of odd order** c > 2/log 2 suffices; for PG(2,p) a second ESS result is improved, further under GRH | [rev] |
| Boros, *PG(2,p^s), p>2 has property B(p+2)*, Ars Combin. 25 (1988) 111–113 (zbMATH; citing papers give 111–114; unresolved), Zbl 0646.51015; the zbMATH title reads "PG(2,p^3)", evidently a typo for p^s | p odd: PG(2,p^e) has a 2p^e-point blocking set with ≤ p+1 points per line, namely {y = x^p} ∪ {y = t x^p} ∪ {(0:1:0)}, N(t) ∉ {0,1} (generalises Bruen–Fisher) | [rev] |
| Béres–Illés, Alk. Mat. Lapok 17 (1993) 397–411, Zbl 0908.90185 | ILP model of "P. Erdős' problem on the covering number of blocking sets"; greedy values | [rev] (repo has read the paper) |
| Illés–Pisinger, J. Heuristics 7 (2001) 59–76 | upper bounds by simulated annealing (values in PRIOR_ART from the 1997 report) | [meta] only: abstract withheld everywhere reachable |

Discrepancy to fix: the brief / PRIOR_ART records Abbott–Liu's constant 2/log 2 for "odd q = p^k, k odd" (taken from
Béres–Illés). The zbMATH review says "planes over a finite field of odd order". It cannot be decided without the
paper. Quote the weaker form until it is read.

New to the repo:

| paper | exact claim | consequence for #1159 | source |
|---|---|---|---|
| G. Tallini, *Some new results on sets of type (m,n) in projective planes*, J. Geom. 29 (1987) 191–199, doi 10.1007/BF01225209 | k² − k[(m+n)(q+1) − q] + mn(q²+q+1) = 0; m = 1 and q = p^h(n−1) ⇒ Baer subplane or unital; m = 1, n ≥ 4 ⇒ k and q are given by P_{s−1}(n), P_s(n), P_{s+1}(n) with P_s = (n−2)P_{s−1} + 1 − P_{s−2}, P_0 = 0, P_1 = 1; (n−m)² ≥ q and gcd(m,n) = gcd(m−1,n−1) = 1 ⇒ q square, n = m+√q | parametrises all (1,n)-sets; wave-33 Prop. C's discriminant D = m²E is this equation | [rev] |
| Biliotti–Francot, *Parameters for sets of type (m,n) in projective planes of prime power order*, JCTA 86 (1999) 395–400, doi 10.1006/jcta.1998.2935 | for fixed m > 0 only finitely many non-standard (q ≠ (n−m)²) parameter sets with q a prime power; all listed for m ≤ 1000; existence left open | two-valued (1,n)-blocking sets with bounded n exist in at most finitely many prime-power planes (for each fixed cap). (Corrected after check:) whether the m = 1 list has non-standard entries with (n−1) \| q is not in the review, so cite Tallini 1987 for Prop. C and this paper for the general finiteness | [rev] |
| Biliotti–Francot, *Blocking sets of type (1,k) in a finite projective plane*, Geom. Dedicata 79 (2000) 121–141, doi 10.1023/A:1005169032357 | numerical restrictions on Tallini's parameters (case \|B\| = y^m); classification of type (1,k) sets with a group transitive on k-secants containing a perspectivity, and with a group flag-transitive on B | class result, any plane | [rev] |
| Batten–Dover, *Blocking semiovals of type (1,m+1,n+1)*, SIAM J. Discrete Math. 14 (2001) 446–457, doi 10.1137/S0895480100338002 | in any projective plane of order q: a blocking semioval (one tangent per point) with line intersections in {1, m+1, n+1} is the triangle (3 lines minus vertices, 3(q−1) points, cap q−1) when q²+q+1 is prime or 3·prime; same for almost all prime powers q ≤ 1024 | no three-valued blocking semioval of bounded cap in those planes; q = 13 (183 = 3·61) is covered | [abs]+[rev] |
| Batten, *Blocking sets with flag transitive collineation groups*, Arch. Math. 56 (1991) 412–416 | flag-transitive blocking set ⇒ Baer subplane or Hermitian unital | cap √q+1; class result | [rev] |
| Biliotti–Korchmáros, *Transitive blocking sets in cyclic projective planes*, Mitt. Math. Sem. Giessen 201 (1991) 35–38, Zbl 0742.51006 | for the orbit U of the index-u Singer subgroup (vu = q²+q+1) and e_i = #{d ∈ D : d ≡ i mod u}: Σ e_i² = q+v; some e_j = 0 ⇒ u ≥ 1+(1+q)/√q; some e_j = 1 ⇒ u ≥ 1+q/(1+√q); U contains no line; the review: "For q ≤ 37, with q²+q+1 not prime, blocking sets U are found" (corrected after check: not "for every such q") | the line loads of U are the e_i, so cap(U) = max e_i ≥ √((q+v)/u). An early published single-Singer-orbit search (corrected after check: not "the earliest"; Brouwer, Eur. J. Comb. 1 (1980), Zbl 0472.05013, and Fisher–Hirschfeld–Thas, Ann. Discrete Math. 30 (1986), Zbl 0589.51020, are earlier Singer-orbit constructions), before the plasma-ai scan in PRIOR_ART | [rev] |
| Cossidente–de Resmini, Contrib. Discrete Math. 3 (2008) 47–51 | transitive and co-transitive **minimal** blocking set in a Desarguesian plane ⇒ Baer subplane, Hermitian curve, or union of cyclic orbits of Singer subgroups ("minimal" restored after check) | class result, no cap | [abs]+[rev] |

Context only (no statement about caps):

* Szőnyi–Gács–Weiner, *On the spectrum of minimal blocking sets in PG(2,q)*, J. Geom. 76 (2003) 256–281, doi
  10.1007/s00022-003-1702-2: survey; final subsection on small planes [rev]; cites Illés–Pisinger (OpenAlex, Semantic Scholar) [meta].
* Gács–Szőnyi, *Random constructions and density results*, DCC 47 (2008) 267–287: survey of random constructions;
  the reference list (Crossref) contains every ESS-line paper (ESS, Abbott–Liu, Boros, Béres–Illés,
  Illés–Pisinger, Kahn 1992/94, Erdős–Lovász). The review gives no cap theorem. Still worth reading for any
  stated improvement of ESS. [rev]+[meta]
* Davydov–Giulietti–Marcugini–Pambianco, Innov. Incidence Geom. 6–7 (2008) 139–151: characters (line
  intersection numbers) of Singer-subgroup orbits. [abs]
* Innamorati, *Minimal blocking sets arising from joining some of the smallest Singer orbits*, Mathematics 14
  (2026) 1137, doi 10.3390/math14071137: unions of small Singer orbits; no cap in the abstract. [abs]
* Botteldoorn–Coolsaet–Fack: PG(2,9) complete classification (J. Geom. 115 (2024) paper 4; 15,429,238 minimal
  blocking sets up to PΓL) and PG(2,11) for nontrivial automorphism group (J. Combin. Des. 33 (2025) 388–398;
  thesis Ghent 2025, unconfirmed: not re-queried). Neither abstract nor review states line-intersection maxima. Their data would give
  c(PG(2,q)) and all cap spectra for q ≤ 9 independently, and the PG(2,11) list presumably contains Klein's set (group of
  order 168; unconfirmed, not in the abstract). This is a possible independent cross-check of the repo's q = 11 minimum-size result, but only for
  sets with nontrivial automorphisms. [rev]/[abs]
* Yi Yu, three unrefereed 2026 deposits (doi 10.5281/zenodo.24803087, .24803080, .24732985) on the block-design
  variant of #664 in translation and André planes with deletions. With no deletions the bound K(p,d) is
  independent of h for order p^{hd}, the same regime as Boros and the translation-plane kernel result already
  in PRIOR_ART. No prime-order content. Their status note says there is no peer review. [abs]
* Héger–Nagy, *Avoiding secants of given size in finite projective planes*: the repo knows this as
  arXiv:2409.14213. It is published in J. Combin. Des. 33 (2025), no. 3, 83–93 (online 30 Dec 2024; corrected
  after check), doi 10.1002/jcd.21968; cite that version. [abs]
* False positives (checked): Alon–Füredi, *Legitimate colorings of projective planes* (1989; colourings in which
  no two lines have the same colour counts, 5 ≤ χ ≤ 8); Batten 1985 (sets of type (1,k,n+1), which contain full
  lines); Rajola–Scafati Tallini 2008 (m-irreducible blocking sets, size bounds); Silverman–Stein 1980
  *Minimal families lacking property B(s) II* (MSC 51E15, no review available, unread).

## 3. Comparison with the repo's table (README, PRIOR_ART)

| q | repo | literature found in this sweep |
|---|---|---|
| 2, 3, 4 | 3 | nothing new |
| 5, 7, 8, 9, 11, 16 | 4 | 7, 8, 9, 11: Illés–Pisinger upper bounds (known). q ≤ 9: derivable from the BCF classification, not stated there |
| 13 | 5 (repo proof) | upper bound 5 only (I–P 24 points, BBW 21 points); no lower bound anywhere |
| 17, 19 | 4 or 5 | nothing |
| 23, 29 | ≤ 5 | nothing |
| p^e, p odd | — | ≤ p+1 (Boros, review confirms the construction) |
| any n | — | ≤ c log n (ESS); c > 2/log 2 for odd Galois orders (Abbott–Liu, review wording) |

No entry of the table changes, and no entry gains or loses a source.

## 4. Consequences and suggested edits

1. Wave-33 memo §3 / §8 (Prop. C): cite Tallini 1987 (primary; covers all p, r) and Biliotti–Francot 1999
   (supporting). Replace "the closed form D = m²E
   and the r ∈ {1,2} argument for p = 3 were not found in the sources read" by "Prop. C is covered by Tallini 1987;
   the finiteness for fixed m is Biliotti–Francot 1999". The full list for m ≤ 1000 should be read to
   check the repo's 210 parameter sets.
2. PRIOR_ART: add Batten–Dover 2001, Batten 1991, Biliotti–Korchmáros 1991 (before the plasma Singer-orbit scan),
   Cossidente–de Resmini 2008, Biliotti–Francot 1999/2000, Tallini 1987. Correct the Abbott–Liu scope wording.
3. Paper (c(PG(2,13)) = 5): the literature claim "no published lower bound c(PG(2,13)) ≥ 5" is now supported by
   the forward citations of Illés–Pisinger and Béres–Illés in three indexes. Wording stays "not found in the
   sources searched".
4. To read if access allows: Gács–Szőnyi 2008 (any ESS improvement), Biliotti–Francot 1999 (parameter list),
   Biliotti–Korchmáros 1991 (which q ≤ 37 and which u give blocking orbits, and their max e_i).

## 5. Files

* `scripts/sweep.py`: zbMATH + OpenAlex + Semantic Scholar queries. Usage: `python3 sweep.py OUTDIR [zb]`. Raw
  answers go to OUTDIR (local scratch, not committed).
* `scripts/sweep_oa_s2.py`: OpenAlex and Semantic Scholar parts only.
* `scripts/extract.py`: merge and deduplicate to `data/candidates.json`; `--triage` prints a reading list.
* `data/candidates.json`: deduplicated metadata (title, authors, year, DOI, Zbl, MSC, which query hit it).
* `data/key_papers.json`: the papers of §2 with claim, read status and repo status.
* `data/s2_status.json`: which Semantic Scholar queries returned data.
