# Wave 36: citation graph around Illés–Pisinger 2001 (12 December 2026)

Status: research memo, reviewed (check.md); no status-changing item: IP01 still unreadable with 2 citers, Boros 1988
confirmed (c(PG(2,p^e)) ≤ p+1); check.md corrections applied below (marked "corrected after check").

Scope: backward references and forward citations (depth 2) of T. Illés, D. Pisinger, *Upper bounds on the
covering number of Galois-planes with small order*, J. Heuristics 7 (2001) 59–76 (IP01), and of its
predecessors (Béres–Illés 1993, Erdős–Silverman–Stein 1983, Abbott–Liu 1985, Boros 1988, Illés–Szőnyi–Wettl 1991).
Sources: zbMATH Open API, OpenAlex, Semantic Scholar, Crossref, arXiv sources of every citing paper on arXiv (read
in local scratch, not stored). Only additions to PRIOR_ART.md and the wave-25 / wave-30 literature memos are reported.

Files: `scripts/fetch.py` (cached HTTP helper; cache directory set by `W36_CACHE`, not committed),
`scripts/crawl.py` (OpenAlex depth 1–2 + Semantic Scholar citations), `scripts/crawl2.py` (depth 2 from the ESS
citers, keyword searches), `scripts/zbmath.py` (zbMATH records and reviews). `data/` holds the JSON metadata
(`crawl_openalex.json`, `crawl_s2.json`, `crawl2.json`, `zbmath.json`) and the curated classification
`data/papers.json`. (After check: the abstracts in the three crawl files, and the review texts and reference lists of the zbMATH
keyword-search hits in `zbmath.json`, were removed before commit; they hold metadata only. Four off-topic titles
were also omitted. The zbMATH records of the cited papers keep their reviews.)

## 1. IP01 itself
- Still unreadable: Springer pages give a JavaScript challenge. The abstract is withheld by zbMATH (licence), by
  Crossref (none deposited), by Semantic Scholar (elided by the publisher) and by OpenAlex.
- zbMATH (Zbl 0967.90082) keywords: Galois-plane, blocking sets, 0-1 programming, simulated annealing, **covering
  number of finite projective planes**, integer linear programming. MSC 90C09, 51E21, 51E15, 05B25, 90C59.
- Backward references (Crossref, 17): Abbott–Liu 1985; Béres–Illés 1993; Boros 1988; Bruen 1970; Bruen–Thas 1977;
  Bruen–Fisher 1974; Burgess 1957; CPLEX manual; Dowsland 1995 (simulated annealing); Erdős–Silverman–Stein 1983;
  Hirschfeld 1979; Illés–Szőnyi–Wettl 1991; Kárteszi 1974; Metropolis et al. 1953; **E. Moorhouse, private
  communication, 1996**; Szőnyi 1992 (Combinatorica); Szőnyi 1992 (Ratio Math.). New detail: the Moorhouse
  communication (he keeps the list of known planes of small order) suggests IP01 may say something about
  non-Desarguesian planes or plane data. This is an inference from the reference list alone.
- Forward citations: **only two** in OpenAlex and Semantic Scholar (Crossref counts 1):
  Szőnyi–Gács–Weiner 2003 (J. Geom. 76; author order corrected after check) and Gács–Szőnyi 2008 (DCC 47). zbMATH marks IP01 "is cited", but its
  `ci:` search returns nothing through the API, and the zbmath.org web page is behind Cloudflare.

## 2. Who introduced the "covering number"
- The term first appears, in what we searched, in the English title of Béres–Illés 1993 ("Computational
  investigation of the covering number of finite projective planes with small order"). zbMATH review (T. Csendes):
  "deals with P. Erdős' problem related to the covering number of blocking sets". The Hungarian title says
  *metszésszám* ("intersection number"). So "covering number" looks like Illés's name for Erdős's quantity
  (= c(Π) / min-max line intersection). This is an inference from titles and reviews, not from a definition we read.
- The concept is older: ESS83 (review by Kleitman: blocking set with at most c log n per line), stated as
  **property B(s)** of the line family by Abbott–Liu 1985 (review: "0 < |F ∩ S| < s for every line F"). Property
  B(s) for general hypergraphs is in Abbott–Liu 1979 (Ars Comb. 7), 1981 (DM 37), 1987 (Combinatorica 7, "On a
  problem of Erdős concerning property B") and 1988 (Ars Comb. 26, m(n,4) ≤ 33; the review also gives m(n,4) ≤ 29
  for n ≥ 48), also Abbott–Liu, Can. Math. Bull. 23 (1980) 429–435 (property B; added after check), and in Levinson–Silverman 1979,
  "Generalizations of property B" (Ann. NY Acad. Sci. 319, 349–353; R. Silverman is the S of ESS). We did not find
  who coined B(s). "Covering number" is not used for c(Π) by anyone else in the graph: everywhere else it means the
  transversal number τ (Füredi; Frankl–Ota–Tokushige).

## 3. Graph size and method
- Depth 1 from IP01, BI93, ESS83, AL85, Boros88, ISW91: 2 + 1 + 6 + 0 + 0 + 27 citing works (OpenAlex; AL85 and
  Boros88 have no recorded citers there).
- Depth 2 through the two IP01 citers: 36 (GSW03) + 25 (GS08) works. Semantic Scholar adds Hungarian PhD theses
  (Mengyán 2008, Harrach 2013) and a few duplicates. In total 83 distinct works.
- Depth 2 through the ESS citers (Füredi 1988, Alon–Füredi 1989, Jensen–Toft 1995, AGY 2026): 198 works, screened
  by keyword (blocking, property B, covering number, projective/Galois plane, transversal, hitting set), giving 44.
- Every citing paper with an arXiv version (25) was grepped in full source for Illés, Pisinger, "covering number",
  Silverman, "property B". Hits only in AGY 2510.15332 (already read) and an unrelated "Property B" in a
  coupon-colouring paper. **No arXiv paper in the graph discusses IP01 or gives c-values.**
- Semantic Scholar keyword search was throttled (429) for most queries. Crossref keyword search gave only noise,
  apart from Biliotti–Francot 2000.

## 4. Relevant papers and exact claims

Reliability key: [R] = zbMATH review; [A] = abstract; [M] = metadata or reference list only; [F] = full text.

**(a) Values or bounds for particular planes**
- IP01 [M]: values unknown (see §1).
- BI93 [R; F read in wave 7]: ILP + greedy for small orders. Nothing new.
- Boros 1988, Zbl 0646.51015 [R]: for every odd p, PG(2,p^e) has a blocking set of size 2p^e with at most p+1
  points on a line: the curves y = x^p and y = t·x^p (norm of t ∉ {0,1}) plus the point at infinity of the y-axis.
  It generalises Bruen–Fisher. Hence c(PG(2,p^e)) ≤ p+1, uniformly in e. Already in PRIOR_ART as "reported"; the
  review now confirms it. The zbMATH title reads "PG(2,p^3)" (Crossref: "PG(2,p^s)"; pp. 111–113 in zbMATH vs
  111–114 in the Crossref references of IP01 and GS08).
- Illés–Szőnyi–Wettl 1991 [R]: the review describes minimal blocking sets for q even from three conics of a pencil
  and for PG(2,q²) from a modified Hermitian curve. **It states no bound on line intersections.** PRIOR_ART's
  "q = 2^r: cap 5/6 [reported]" is therefore still second-hand. Three conics give ≤ 6 per line trivially, so the
  claim is plausible, but it is not confirmed.
- Botteldoorn–Coolsaet–Fack, J. Geom. 115, online 2023, doi 10.1007/s00022-023-00702-5 (PG(2,9), full classification of minimal blocking sets) and JCD 2025
  33 (2025) 388–398, doi 10.1002/jcd.21995 (PG(2,11), all minimal blocking sets with nontrivial automorphism group;
  the trivial-group case is called "infeasibly large") [A]. They give no caps, but they are
  complete data sets from which c restricted to minimal blocking sets (q = 9), or to symmetric ones (q = 11),
  could be read. New to the repo. Not needed for q = 9, 11 (c = 4 known), but this group's methods are the
  natural tool for q = 13.

**(b) General bounds**
- ESS83, Zbl 0521.05004 [R]: c log n by random choice; also a less efficient constructive example.
- Abbott–Liu 1985, Zbl 0597.05017 [R]: c > 2/log 2 for planes over fields of odd order; for PG(2,p) a further ESS
  result is improved, more under GRH.
- Silverman–Stein 1992, IJCGA 2(4) 437–442, doi 10.1142/S021819599200024X, Zbl 0776.68114 [R]: O(n³) algorithm constructing a blocking set of a
  plane of order n. The review gives no intersection bound (pages and Zbl number are new to the repo).
- Yi Yu, three Zenodo deposits (2026) [A, unrefereed by the author's own statement]; three different settings
  (separated after check): (i) zenodo.24803087: translation planes of order q = p^{hd} from d-dimensional spreads
  over F_{p^h}; after deleting ≤ q^{2−ε} points, a set meets each residual line 1..K(p,d,ε,δ,η) times,
  independent of h; the abstract states explicitly that "the universal constant bound for unrestricted projective
  planes" remains open; (ii) zenodo.24803080: punctured completions of translation planes of order s^{rd} with
  kernel ⊇ F_{s^r}, K = K(s,d,ε,γ,η); (iii) zenodo.24732985: punctured André planes of order s^{rd}, constant
  C(s,d,ε,η), each line retaining ≥ ηq points. With no deletion (i) would be a
  fixed-(p,d) O(1) result for translation planes (an inference, not stated in the abstracts), in line with the known fixed-characteristic boundedness (Boros,
  repo's kernel results, 1337isnot1337). New to the repo. Not checked.
- Yi Yu, *Partial results on Erdős problems, Part V (1056–1209)*, doi 10.5281/zenodo.24762576 [A]: unrefereed
  collection of 99 notes on 31 problems in that range. The abstract does not say whether #1159 is one of them.
  **Watch item; not read.**
- **No paper in the graph proves c(Π) → ∞ for any family, or a lower bound c ≥ 5 for any plane.** No O(1) result
  for prime orders. (This is negative search evidence only.)

**(c) Related**
- Szőnyi–Gács–Weiner 2003 (author order corrected after check), J. Geom. 76, 256–281, doi 10.1007/s00022-003-1702-2, Zbl 1032.51011 [R]: survey of the spectrum of minimal blocking
  set sizes; constructions of size c·q log q; a subsection on planes of small order; cites IP01. Full text not
  reachable.
- Gács–Szőnyi 2008, DCC 47, 267–287 (online 2007), doi 10.1007/s10623-007-9149-3, Zbl 1185.51011 [R + reference list from zbMATH]: random constructions of
  minimal blocking sets and maximal partial spreads; a survey of random techniques. Its 91 references include ESS83,
  AL85, Boros88, BI93, IP01, ISW91, Erdős–Lovász 1975, Kahn 1992/1994, Kim–Vu, Alon–Bollobás–Kim–Vu. It is the
  **one post-2001 paper whose bibliography covers the whole covering-number line**, so it is the most likely place
  for a statement of the problem's status in 2007. Not readable here.
- Alon–Füredi 1989, Graphs Combin. 5, 96–106 (zbMATH; Crossref 95–106), Zbl 0728.51009 [R]: legitimate colourings (no two lines with the same
  colour-count vector), 5 ≤ χ(P_n) ≤ 8 for large n. Cites ESS83. Bissacot–Doin 2017 [A]: 42 colours suffice for
  every order (entropy compression).
- Füredi 1988 (Matchings and covers in hypergraphs) and Jensen–Toft 1995 (Graph coloring problems, ch. 15; Crossref
  dates the chapter 1994, pp. 231–250) cite ESS83 [M]. Their context was not read. Added after check: the chapter's
  OpenAlex abstract lists section titles including "Property B(s)" and "Finite Projective Planes", so the
  Jensen–Toft problem book very likely states the question (not read).
- Biliotti–Francot 2000, Geom. Dedicata 79, 121–141, Zbl 0948.51009 [R, reviewer J. Eisfeld]: sets of type (1,k) (every line meets in 1 or k points),
  Tallini's conditions, classification under large groups. This is the two-value extreme of c(Π).
- Markó 2025, Art Discrete Appl. Math. [A]: 2-colourings of odd-order planes, ≥ 13q/8 nonuniform lines unless
  trivial (companion of Blokhuis–Markó–Szőnyi–Weiner 2610.41357, already known).
- Héger–Nagy, JCD 25 (2017) 293–309 (online 2016), doi 10.1002/jcd.21527 [A]: dominating sets in projective planes (stability).
- Mishra–Santonastaso, Acta Arith. (2025), doi 10.4064/aa250104-8-7 (added after check): journal version of the
  arXiv work listed in wave 25; no line caps.
- Unrefereed Zenodo 2026: Shuo Zhang, m₉(2,11) = 89 (triple blocking sets of PG(2,11) have ≥ 44 points); XunDi Bai,
  Kriesell's conjecture (partition of PG(2,q) into ⌊q/2⌋ blocking sets): (corrected after check) zenodo.24931440
  proves PG(2,q) (and AG(2,q)) for every odd q; zenodo.24917172 proves the **affine** version for square q (its
  abstract says the projective case was previously known for square q) and adds every q ≤ 37. Still open per the
  odd-q abstract: q = 2^{2h+1} ≥ 128. The second
  touches the wave-30 disjoint-blocking-set discussion.

## 5. Summary by strength
- **Solid:** IP01 has 2 recorded citers (GSW03, GS08), both Budapest surveys. No later paper in OpenAlex, Semantic
  Scholar or Crossref builds on its table. The abstract and review are withheld by every API. Boros 1988 is now
  confirmed by review (c(PG(2,p^e)) ≤ p+1). The ISW91 review does not support the "cap 5/6 for q = 2^r" attribution.
- **Heuristic:** "covering number" = Illés's name (BI93, 1993) for Erdős's min–max quantity. IP01 may use Moorhouse's
  plane data. GS08 is the best candidate for a post-IP01 status statement.
- **Not evidence:** the absence of c → ∞ or c ≥ 5 results is a search result (depth 2, ~280 works screened by
  title, abstract or review), not a proof that none exists. MathSciNet, Springer full texts and zbMATH's
  citation lists were not accessible.
