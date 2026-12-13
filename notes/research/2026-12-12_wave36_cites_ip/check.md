# Check of the wave-36 citation-graph memo (12 December 2026)

Every bibliographic claim in `memo.md` and `data/papers.json` was re-queried here, independently of the wave's
own crawl. Sources: zbMATH Open API (by Zbl number), Crossref, OpenAlex (including `cites:` filters and
`referenced_works`), Semantic Scholar (`/citations`), and arXiv API spot searches. zenodo.org and api.datacite.org
were not reachable, so the Zenodo DOIs were checked through their OpenAlex records.

Scripts: `scripts/verify.py` (records by Zbl/DOI, forward citations) and `scripts/verify2.py` (ESS83 citers,
Abbott–Liu B(s) papers, spot searches). Both reuse `scripts/fetch.py`. Output: `data/verify.json` and
`data/verify2.json` (metadata, zbMATH reviews and abstracts only). In the Zenodo abstracts the authors' production
notes were replaced by a placeholder.

Verdicts:
- **VERIFIED**: the bibliographic data match and the claim is stated in the review or abstract we re-read.
- **UNVERIFIED**: not re-checkable here, or an inference or negative search result.
- **WRONG**: contradicted by the source.

## STATUS-CHANGING items
**None.** Nothing re-read here proves c(Π) → ∞ for any family, or gives c ≥ 5 for any plane, an O(1) bound for prime
orders, or a counterexample to the repo's beliefs. One unrefereed abstract (Yi Yu, zenodo.24803087) states
explicitly that "the universal constant bound for unrestricted projective planes" remains open.

## 1. IP01 (Illés–Pisinger, J. Heuristics 7 (2001) 59–76, doi 10.1023/A:1026517829321)
- Title, authors, year, volume, issue, pages, DOI and Zbl 0967.90082: **VERIFIED** (zbMATH, Crossref, OpenAlex
  W2130964243).
- zbMATH keywords (including "covering number of finite projective planes") and MSC 90C09, 51E21, 51E15, 05B25, 90C59:
  **VERIFIED**.
- Abstract and review withheld everywhere: **VERIFIED**. zbMATH returns its licence notice, Crossref has no
  abstract, OpenAlex has no abstract and Semantic Scholar's is empty. The Springer JavaScript challenge was not
  re-tested (**UNVERIFIED** here; consistent with wave 25).
- 17 Crossref references, including "Moorhouse, E. Private communication, 1996": **VERIFIED** (all 17 listed in
  `data/verify.json`). The reading "may treat non-Desarguesian planes" is speculation and is labelled as such in
  the memo.
- Forward citations: OpenAlex 2 (GSW03, GS08), Semantic Scholar 2 (the same two), Crossref
  is-referenced-by-count 1. **VERIFIED.** zbMATH state "is cited": **VERIFIED**.
- PRIOR_ART.md already records IP's values for q = 7, 8, 9, 11, 13 from the 1997 DIKU report and posted point files.
  The memo's "values still unknown" means the values at q ≥ 17 in the 2001 table. That matches wave 25.

## 2. "Covering number" terminology
- BI93 (Zbl 0908.90185): English title "Computational investigation of the covering number of finite projective
  planes with small order". Review by T. Csendes: "deals with P. Erdős' problem related to the covering number of
  blocking sets". **VERIFIED.**
- Hungarian title with *metszésszám*: **VERIFIED** through IP01's Crossref reference ("Kis rendű projektív síkok
  metszésszámának számítógépes vizsgálata"). The English title in that reference is given as the authors' own
  translation.
- That BI93 is the *earliest* use, and that the term is Illés's name for c(Π): **UNVERIFIED** (a negative search and
  an inference, labelled as such in the memo).
- Minor: GS08's reference list writes "Béres T." for L. Béres and dates BI93 "1993/1997". This is an error in GS08,
  not in the memo.

## 3. Values or bounds for particular planes
| claim | verdict | note |
|---|---|---|
| Boros 1988, Zbl 0646.51015: odd p, PG(2,p^e) has a blocking set of 2p^e points with ≤ p+1 per line (y = x^p, y = t·x^p, N(t) ∉ {0,1}, plus the point at infinity of the y-axis); generalises Bruen–Fisher | **VERIFIED** | zbMATH review (no reviewer named). zbMATH title reads "PG(2,p^3)", pp. 111–113; IP01's and GS08's Crossref references give pp. 111–114. c(PG(2,p^e)) ≤ p+1 follows directly. |
| ISW91, Zbl 0741.51013: the review states no line-intersection bound | **VERIFIED** | Cherowitzo's review: SRS bounds q+1 ≤ \|B\| ≤ q^{3/2}+1, modified Hermitian curve, three conics of a pencil for even q. "≤ 6 per line" is the memo's own (correct) remark: each conic meets a line in ≤ 2 points. The "cap 5/6" attribution stays second-hand. |
| Botteldoorn–Coolsaet–Fack, PG(2,9), J. Geom., doi 10.1007/s00022-023-00702-5 | **VERIFIED** | Crossref: J. Geom. vol. 115, issued 2023 (online). The abstract gives a full classification and no line caps. |
| Botteldoorn–Coolsaet–Fack, PG(2,11) with nontrivial group, JCD, doi 10.1002/jcd.21995 | **VERIFIED** | JCD 33 (2025) 388–398. The abstract says the trivial-group case is "infeasibly large". |

## 4. General bounds
| claim | verdict | note |
|---|---|---|
| ESS83, Zbl 0521.05004 (Kleitman): x = c·log n by random choice, plus a less efficient constructive example | **VERIFIED** | |
| AL85, Zbl 0597.05017 (Porte): ESS needs c > 2e; for odd-order fields c > 2/log 2; PG(2,p) improvement, more under GRH | **VERIFIED** | |
| Silverman–Stein 1992, IJCGA 2(4) 437–442, Zbl 0776.68114: O(n³) algorithm; the review gives no intersection bound | **VERIFIED** | Addition: DOI 10.1142/S021819599200024X (from zbMATH). |
| Yi Yu, zenodo.24803087: translation planes from d-dim spreads over F_{p^h}, q = p^{hd}; delete ≤ q^{2−ε}; set meets each residual line 1..K(p,d,ε,δ,η) times, independent of h | **VERIFIED** (abstract) | Unrefereed (author's statement). Concerns the block-design variant of #664. Explicitly says the #1159-type universal bound is open. |
| Yi Yu, zenodo.24803080 | **VERIFIED** (abstract) | Setting: punctured completions of translation planes of order s^{rd} with kernel ⊇ F_{s^r}, and K = K(s,d,ε,γ,η). Yi Yu, zenodo.24732985: punctured André planes of order s^{rd} with C(s,d,ε,η), retaining ≥ ηq per line. The memo merges these three settings into one sentence. Its content is right, but they are three different results. |
| "With no deletion this is a fixed-characteristic O(1) result" | **UNVERIFIED** (inference) | Consistent with the hypotheses as stated (zero deletions is allowed), but not stated in the abstracts. Not status-changing: fixed-characteristic boundedness is already known (Boros 1988). |
| Yi Yu, Part V (1056–1209), zenodo.24762576: 99 notes on 31 problems, unrefereed; the abstract does not say whether #1159 is covered | **VERIFIED** | Whether #1159 is inside is still **UNVERIFIED** (zenodo.org was not reachable). Watch item stands. |
| No paper proves c → ∞, c ≥ 5, or O(1) for primes | **UNVERIFIED** (negative) | Independent spot searches found nothing contrary: 5 OpenAlex keyword queries (2001 onward), zbMATH keyword queries and 3 arXiv API queries. |

## 5. Related works
| claim | verdict | note |
|---|---|---|
| GSW03, J. Geom. 76 (2003) 256–281, doi 10.1007/s00022-003-1702-2, Zbl 1032.51011; Storme review; subsection on planes of small order; cites IP01 | **VERIFIED** | **Author order is wrong in memo.md**: Crossref, zbMATH and OpenAlex all give **Szőnyi, Gács, Weiner**. memo.md writes "Gács–Szőnyi–Weiner"; papers.json has the correct order. |
| GS08, DCC 47 (2008) 267–287, doi 10.1007/s10623-007-9149-3, Zbl 1185.51011; 91 references including ESS83, AL85, Boros88, BI93, IP01, ISW91, Kahn 1992/1994, Kim–Vu, ABKV, Erdős–Lovász | **VERIFIED** | Online 2007 (Crossref "issued" 2007). IP01 is cited there as "(2000)". That GS08 is the likely place for a status statement is an inference. |
| Alon–Füredi 1989, Graphs Combin. 5, Zbl 0728.51009: 5 ≤ χ ≤ 8 for large n; cites ESS83 | **VERIFIED** | Pages: zbMATH 96–106, Crossref 95–106 (minor). ESS83 is in the 6 Crossref references. |
| Bissacot–Doin 2017, doi 10.13140/rg.2.2.10886.73283: 42 colours for every order | **VERIFIED** (abstract) | Not peer reviewed (ResearchGate DOI). |
| Füredi 1988 (Graphs Combin. 4 115–206) and Jensen–Toft (Hypergraphs chapter) cite ESS83 | **VERIFIED** | OpenAlex `cites:W2101258583` gives exactly 6 works: Füredi 1988, Alon–Füredi 1989, Jensen–Toft chapter, IP01, GS08, AGY 2026. **Addition:** the Jensen–Toft chapter's OpenAlex abstract lists its section titles, which include "Property B(s)" and "Finite Projective Planes". The chapter very likely states the ESS / #1159 question as a problem; not read. Crossref dates the chapter 1994 (book 1995), pp. 231–250. |
| Szőnyi 1997, FFA 3 187–202: "cites ESS83 (OpenAlex)" (papers.json) | **WRONG** | ESS83 (W2101258583) is not among Sz97's OpenAlex referenced_works. Sz97 entered the graph as a citer of Füredi 1988 (`ess_level2/W2005616548` in crawl2.json). This claim is in papers.json only, not in memo.md. |
| Biliotti–Francot 2000, Geom. Dedicata 79 121–141, Zbl 0948.51009: sets of type (1,k), Tallini, large groups | **VERIFIED** | Reviewer J. Eisfeld. |
| Markó 2025, Art Discrete Appl. Math. 9 #P1.08, doi 10.26493/2590-9770.1803.58a: ≥ 13q/8 nonuniform lines unless trivial | **VERIFIED** | |
| Héger–Nagy, "Dominating sets in projective planes", doi 10.1002/jcd.21527 | **VERIFIED** | JCD 25 (2017) 293–309, online 2016. |
| Abbott–Liu B(s) papers: Ars Comb. 7 (1979) 255–260; DM 37 (1981) 135–141; Combinatorica 7 (1987) 215–219; Ars Comb. 26 (1988) 59–68 with m(n,4) ≤ 33 | **VERIFIED** | The 1988 review also gives m(n,4) ≤ 29 for n ≥ 48. Also found: Abbott–Liu, Can. Math. Bull. 23 (1980) 429–435 (property B). |
| Levinson–Silverman 1979, Ann. NY Acad. Sci. 319 349–353, Zbl 0482.05005, keyword "property Bk", no review | **VERIFIED** | |
| Shuo Zhang, zenodo.24887307: triple blocking sets of PG(2,11) have ≥ 44 points, m₉(2,11) = 89 | **VERIFIED** (abstract) | Unrefereed. |
| XunDi Bai, zenodo.24931440 and .24917172: "Kriesell's conjecture for all odd q and all square q" | **VERIFIED as a status, attribution partly WRONG** | The odd-q deposit proves PG(2,q) (and AG(2,q)) for every odd q. The square-q deposit proves the **affine** version for square q. Its abstract says the projective conjecture was "previously known ... for square q", and it adds every q ≤ 37. Still open (per the odd-q abstract): q = 2^{2h+1} ≥ 128. |

## 6. Process claims
- Graph sizes (83 distinct works at depth 2 via the IP01 citers; 198 → 44 via the ESS citers; about 280 screened):
  **UNVERIFIED** (not re-run). The ESS83 depth-1 count of 6 is **VERIFIED**.
- The grep of the arXiv sources of 25 citing papers: **UNVERIFIED** (not re-run).
- "In crawl2.json I replaced 9 abstracts ... with a placeholder": **WRONG (incomplete)**. `data/crawl2.json` still
  holds 6 strings of the kind the rule excludes (authors' production notes naming their tools, or titles naming that
  field):
  - 2 titles: `ess_level2/W2005616548/relevant[4]` and `openalex_search/"Erdos Silverman Stein blocking set"[14]`;
  - 4 abstracts: `openalex_search/"blocking set meeting every line in few points"[46]`,
    `"two-colouring projective plane lines bounded intersection"[33]`,
    `"Galois plane blocking set integer programming"[25]` and `[41]`.
  These violate the repo rule and should be scrubbed before commit. They were left untouched here.

## 7. Small additions found while checking
- Mishra–Santonastaso, "Blocking sets and power residues modulo integers with bounded number of prime factors",
  Acta Arith. (2025), doi 10.4064/aa250104-8-7. This is the journal version of the arXiv work listed in wave 25;
  it has no line caps there.
- The Jensen–Toft chapter section titles (see §5). This is the most concrete pointer so far to a problem-book
  statement of the question.
