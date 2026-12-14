# Wave 41: forward citations of Boros 1988 and the other early c(Π) papers, plus a keyword sweep

Status: research memo, reviewed (check.md); no indexed follow-up of Boros 1988 / Abbott–Liu 1985 beyond works already in the repo, nothing status-changing; one wrong author attribution (Silverman) and some read-status / novelty flags corrected.

Date: 2026-12-12 (queries ran 12–13 Dec). Direction: literature. Seeds:
- Boros 1988 (Zbl 0646.51015);
- Abbott–Liu 1985 (Zbl 0597.05017) and the Abbott–Liu property-B(s) papers (1981 DM "On property B(s), II";
  1987 Combinatorica; Abbott–Hanson–Liu 1981);
- Silverman–Stein 1980;
- Erdős–Silverman–Stein 1983 (Zbl 0521.05004);
- Illés–Szőnyi–Wettl 1991;
- Alon–Füredi 1989;
- Bissacot–Doin 2017.

This memo reports only additions to PRIOR_ART.md (repo root) and to the wave-25, wave-30 and both wave-36 literature
memos. The wave-36 memos already covered OpenAlex depth 1 from ESS83, AL85, Boros88 and ISW91, and depth 2 through
the ESS citers (Alon–Füredi among them). This sweep adds:
- Semantic Scholar citations for the seeds;
- OpenAlex citers of Bissacot–Doin and of the Abbott–Liu B(s) papers;
- OpenAlex full-text citation-string search, which finds citers that OpenAlex does not link;
- the keyword sweep.

Read-status key:
- [rev] = zbMATH review;
- [abs] = abstract;
- [src] = arXiv source read or grepped (local scratch, not stored);
- [meta] = metadata only.

## 0. Summary

* **Nothing found bears on c(Π) beyond what the repo already records.** No citing work and no keyword hit gives a
  value of c(Π), a lower bound c ≥ 5, an O(1) bound for prime orders, or c → ∞ for any family. (This is negative
  search evidence.)
* **Most important finding:** the forward-citation record of Boros 1988 and Abbott–Liu 1985 is close to empty in
  every open index.
  - OpenAlex has 0 linked citers for each. Semantic Scholar does not match either paper. zbMATH's `ci:` search
    returns nothing through the API.
  - OpenAlex full-text search for the citation strings finds only works already in the repo:
    - Boros: Asgarli–Ghioca–Yip 2026 and Yi Yu, zenodo.24732985;
    - AL85: AGY 2026 and the Jensen–Toft chapter.
  - Known citers that the indexes miss: Béres–Illés 1993, Illés–Pisinger 2001 and Gács–Szőnyi 2008 (reference lists;
    the check confirmed IP01 and GS08 via Crossref open reference lists; BI93 is UNVERIFIED here).
  - So the "p+1 for PG(2,p^e)" line (Boros) and the Abbott–Liu constant were never followed up in any indexed work
    after 2008, except AGY 2026, as far as these indexes show (negative search evidence). No work found here
    improves Boros's bound for fixed p.
  - The repo's statement "fixed characteristic is bounded (Boros); prime orders open" is the literature's state as
    far as these indexes show.
* **The phrase "blocking arc"** gives nothing in the finite-geometry sense on arXiv (2 hits, both off topic), on
  OpenAlex (0) or on Crossref (noise). On zbMATH it matches only as free text (OR-like), and the 824 distinct hits,
  filtered by keyword, contain no paper on (k,n)-arcs without external lines in the sense of c(Π).
  - The objects the literature does study under nearby names are not c(Π):
    - "blocking sets of external lines to a conic or quadric" (Aguglia–Korchmáros, Giulietti, De Bruyn et al.);
    - "hyperfocused arcs";
    - "blocking semiovals" (already in the repo via Batten–Dover);
    - "blocking sets of index k".

## 1. Forward citations, depth 1 (data/oa_forward.json, data/s2_forward.json, data/oa_fulltext.json)

| seed | OpenAlex citers | Semantic Scholar | items not already in the repo |
|---|---|---|---|
| Boros 1988 (W7249243999) | 0 | no match | none (full-text: AGY 2026, Yi Yu zenodo.24732985, both known) |
| Abbott–Liu 1985 (W7249094792) | 0 | no match | none (full-text: AGY 2026, Jensen–Toft, both known) |
| Abbott–Liu, On property B(s) II, DM 1981 (W1980155286) | 2 | 3 | Landman–Robertson, *Ramsey Theory on the Integers* 2nd ed. (2014) [meta]: integer colourings, no bearing |
| Abbott–Liu, Combinatorica 1987 (W2296168133) | 1 | 1 | none (Jensen–Toft only) |
| Abbott–Hanson–Liu 1981 (W2044328054) | 2 | — | Füredi 1991, r-multihypergraphs with given maximum degree [meta]: no bearing |
| Silverman–Stein 1980 (W7249330670) | 0 | — | — |
| ESS 1983 (W2101258583) | 6 | 5 | none (Jensen–Toft "Graph Coloring Problems" book record is a duplicate of the known chapter) |
| ISW 1991 (W2605050281) | 27 | 32 | Honold–Kiermaier (Hjelmslev arcs), Maturo–Zannetti 2002 (Rédei sets, quasigroups), Mengyán 2008 CDM and thesis (Mengyán already named in a wave-36 memo), a risk-theory paper (index error), MTA–ELTE manuscript collections [meta]: none bear on c |
| Alon–Füredi 1989 (W2046223482) | 7 | no match | Czerwiński, arXiv:2611.40105 (Burris–Schelp, edge colourings) [meta]: no bearing (already in wave-36 data as an arXiv DOI). The other six are known (BMS(W) 2610.41357, Nagy–Weiner 2605.23644, Bissacot–Doin) or off topic (Alon–Naor, Alon–Zaks) |
| Bissacot–Doin 2017 (W2766860801) | 3 | no match | Achlioptas–Iliopoulos–Sinclair (FOCS 2019, arXiv:1805.02026) and Iliopoulos's thesis [src]: cite BD17 only as an entropy-compression method; Wanless–Wood (arXiv:2008.00775, known) [src]: one citation in a list, no projective-plane statement |

Checked in source because the title suggested a possible bearing:
- Bíró–Hamburger–Pór–Trotter, arXiv:1402.5113 (cites ISW91) [src]. It uses ISW91 only for the bound d ≤ q√q+1 on a point
  set X and a line set Y with no incidences. No bearing.

## 2. Keyword sweep (data/keywords.json)

Queries were run on four indexes:
- zbMATH: 22 queries;
- OpenAlex: 13;
- Crossref: 6;
- arXiv API: 10.

The phrases covered: blocking arc(s), blocking (k,n)-arc, arcs with no external line, blocking set + bounded
intersection / few points / each line at most, property B(s) + projective plane, Erdős + blocking set, sets of type
(1,n), two-sided line bounds, and blocking semiovals. Additions, all without bearing on c(Π):

- **Cherowitzo–Holder, *Blocking sets of index three*, arXiv:1206.0317** [src]. False positive: "index" is the least
  number of lines covering the set (Beutelspacher–Eugeni 1985), so a set of index three has a line with more than
  q/3 of its points, i.e. caps of order q. (Already in wave-36 data; not new to the repo.)
- **Bruen–Silverman, *Arcs and blocking sets* I (LMS LN 49, 1981, Zbl 0472.51006) and II (EJC 1987, Zbl
  0638.51013)** [rev for II only; zbMATH has no review text for I]. (Check correction: zbMATH attributes
  Bruen–Silverman I/II to Robert Silverman, while ESS 1983 is attributed to Ruth Silverman, so this is not the S of
  ESS; II was already in a wave-36 reference list.) The review of II gives only |S| ≥ q+1+√(2q) for non-square q (the
  Blokhuis–Brouwer bound). No cap statement.
- **Blokhuis, *Blocking sets in desarguesian planes*, in *Combinatorics, Paul Erdős is eighty* Vol. 2 (1996), Zbl
  0849.51005** [rev]. Survey on minimum sizes. The review does not mention the ESS question. It is a possible place
  for an early statement of the problem; the repo has read only the ICM 2002 survey.
- **Bhowmick–Roche-Newton, *Counting arcs in F_q²*, DCG 2024, arXiv:2209.03064** [abs]. Containers for 2-arcs,
  |A(q)| ≤ 2^{(1+o(1))q}. The same method family as Nie 2609.07736. Context only.
- **Zuanni 1993, Zbl 0807.51010** [rev]. Blocking sets dually contained in a k-arc (the Bruen–Fisher family; the
  cap ≤ k−1 is an elementary dual count, not stated in the review). The repo already has Bruen–Fisher Thm 1 as a seed family; nothing new on caps.
- **Kiss–Szőnyi, *Finite Geometries* (CRC 2019)**: chapter DOIs 10.1201/9781315120072-6 ("Arcs, ovals and
  blocking sets") and -7 ("(k,n)-arcs and multiple blocking sets") [meta]. The book is on PRIOR_ART's unread list;
  chapter -7 is already in wave-37 data, only -6 is new. Guess (unread content): these chapters are a likely place
  for a current statement of the ESS / covering-number problem.
- **Kim–Lund–Pham–Yoo, FFA 2023** [rev]. Separate thresholds for a random set to be blocking and for ℓ-rich flats.
  No joint statement, so it is no better than ESS. Context only.
- Crossref noise worth one line: Salim 2025 "blocking set (97,2) in PG(2,17)" and Aziz 2004 "(47,5)-arcs in PG(2,13)"
  [meta; not re-queried in the check]. These are Iraqi-journal (k,n)-arc constructions of the kind PRIOR_ART already lists (complement
  viewpoint). The (47,5)-arc of PG(2,13) has a complement of 136 points, so it is irrelevant to the 22..37 window.

## 3. Coverage and gaps

- Semantic Scholar: the paper endpoints worked for 4 seeds. Title matching failed for Boros88, AL85, AF89 (DOI
  lookup "not found"), BD17 and SS92. The keyword search endpoint returned HTTP 429 throughout and was abandoned.
- zbMATH forward citations (`ci:`) do not work through the API. The zbmath.org web interface was not used.
- Crossref has no open forward-citation data. It was used for keyword queries only.
- No full texts were read except the arXiv sources marked [src], which were grepped in local scratch and not stored.

## 4. Suggested edits

1. PRIOR_ART.md: record that Boros 1988 and Abbott–Liu 1985 have no indexed follow-up after Gács–Szőnyi 2008
   except AGY 2026 (searched in OpenAlex, OpenAlex full text, Semantic Scholar and zbMATH; 2026-12-13).
2. Reading list, if access allows: the Kiss–Szőnyi chapters 6–7 and Blokhuis 1996 (Erdős-80 volume). These are the
   most likely places for a statement of the problem's status not yet seen by the repo.

## 5. Files

- `scripts/fetch.py`: cached HTTP helper (cache directory from `W41_CACHE`, not committed).
- `scripts/crawl_oa.py`: OpenAlex `cites:` crawl, output `data/oa_forward.json`.
- `scripts/s2_forward.py`: Semantic Scholar match and citations, output `data/s2_forward.json`.
- `scripts/oa_fulltext.py`: OpenAlex full-text citation-string search, output `data/oa_fulltext.json`.
- `scripts/keywords.py`: zbMATH / OpenAlex / Crossref / arXiv keyword sweep, output `data/keywords.json` (metadata,
  zbMATH review excerpts and arXiv abstracts).
- `data/classified.json`: curated classification of the items in §1–§2, with read status (`new_to_repo` flags
  corrected after check.md).
- `data/keywords.json` is 1.4 MB (under the 5 MB limit); regenerate with `scripts/keywords.py`.
  Two off-topic noise hits (multi-robot planning titles) were dropped from it after the sweep, and one author name
  in `data/oa_fulltext.json` was abbreviated to an initial; neither affects any conclusion.
