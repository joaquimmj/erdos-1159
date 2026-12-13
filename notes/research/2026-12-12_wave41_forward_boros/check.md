# Check of the wave-41 memo (forward citations of Boros 1988 and others, keyword sweep)

Date: 2026-12-13. Every claim below was re-queried independently: OpenAlex (work records, `cites:` filter,
`fulltext.search`), zbMATH Open API (`an:` lookups, review text, author codes, `ci:`), Crossref (DOI metadata and
open reference lists), Semantic Scholar (citations endpoint, title match) and the arXiv API. For the four [src]
claims the arXiv sources were fetched to local scratch, grepped and not stored. Reproduction:
`scripts/check_verify.py` (log only; Semantic Scholar with `--s2`).

Marks: **VERIFIED** = metadata confirmed and the claim is stated in the accessible text (abstract, review or
source); **UNVERIFIED** = could not be confirmed from accessible text; **WRONG** = contradicted by the source.

## Verdict

- No item is STATUS-CHANGING. Nothing found gives a value of c(Π), a bound c ≥ 5, an O(1) bound for prime
  orders, or c → ∞ for a family. The repo's position (fixed characteristic bounded via Boros; prime orders open) stands.
- The headline claim (no indexed follow-up of Boros 1988 / Abbott–Liu 1985 apart from works already in the repo)
  is VERIFIED. Extra check done here: OpenAlex citers of Illés–Pisinger 2001 (2: Gács–Szőnyi 2008 and a 2003
  blocking-set spectrum paper) and of Gács–Szőnyi 2008 since 2009 (24; the titles are complete-arc sizes, strong
  blocking sets / minimal codes, coupon colourings, quadric spreads, AGY 2026). None of them is a c(Π) paper.
- Errors found: one WRONG attribution (Silverman identity); one wrong read-status tag (Bruen–Silverman I has no
  zbMATH review); several `new_to_repo: true` flags in `data/classified.json` are inaccurate (the items already
  occur in wave-36 data files); the 4th author of Biró et al. is omitted. None changes a conclusion.

## 1. Seed records and forward-citation counts

| claim | result | evidence |
|---|---|---|
| Boros 1988 = W7249243999, Zbl 0646.51015, 0 OpenAlex citers | **VERIFIED** | OA count 0. zbMATH title reads "PG(2,p^3), p>2 has property B(p+2)", Ars Combin. 25, 111–113. The review says: for every odd prime p, PG(2,p^e) has a blocking set of size 2p^e with at most p+1 points on a line (two curves y=x^p, y=tx^p plus one point). So "c(PG(2,p^e)) ≤ p+1" is stated in the review. |
| Abbott–Liu 1985 = W7249094792, Zbl 0597.05017, 0 OA citers | **VERIFIED** | OA count 0. The review states c > 2/log 2 for planes over fields of odd order, and an improvement for PG(2,p) (stronger under GRH). |
| Semantic Scholar cannot match Boros88, AL85; AF89 DOI "not found" | **VERIFIED** | `search/match` gives "Title match not found" for both titles; `paper/DOI:10.1007/BF01788662` gives "not found". |
| zbMATH `ci:` returns nothing through the API | **VERIFIED** | `ci:0646.51015`, `ci:0597.05017`, `rf:0646.51015` all return "No results found". |
| OA full text: Boros string → AGY 2026 (W4415879046), Yi Yu (W7241970510); AL85 string → AGY 2026, Jensen–Toft (W4237818372) | **VERIFIED** | Same hits. The "B(p+2)" query also returns two unrelated harmonic-analysis papers (W2063550606, 2011; W3095875270, 2008), which the memo rightly ignores. |
| Béres–Illés 1993, Illés–Pisinger 2001, Gács–Szőnyi 2008 cite Boros/AL85 although indexes miss it | **VERIFIED** for IP2001 and GS08 (Crossref open reference lists contain both Boros 1988 and Abbott–Liu 1985; OpenAlex links neither). Béres–Illés 1993: **UNVERIFIED** here (no open reference list). |
| AL81 "On property B(s), II" (DM, doi 10.1016/0012-365x(81)90213-2): OA 2, S2 3 citers | **VERIFIED** | OA: AL87, Jensen–Toft. S2: Landman–Robertson 2014, Jensen–Toft "Graph Coloring Problems", AL87. |
| AL87 Combinatorica (W2296168133): 1 citer | **VERIFIED** | Jensen–Toft only. |
| Abbott–Hanson–Liu 1981 (W2044328054): 2 citers incl. Füredi 1991 | **VERIFIED** | Füredi 1988 "Matchings and covers", Füredi 1991 (doi 10.1017/s1446788700032699, J. Austral. Math. Soc. A, Apr 1991). |
| Silverman–Stein 1980 (W7249330670): 0 | **VERIFIED** | |
| ESS 1983 (W2101258583): OA 6, S2 5, nothing new | **VERIFIED** | OA: Füredi 1988, Gács–Szőnyi, Alon–Füredi, Illés–Pisinger, Jensen–Toft, AGY 2026. S2: AGY, GS, Jensen–Toft book, Füredi 1988, IP2001. |
| ISW 1991 (W2605050281): OA 27, S2 32 | **VERIFIED** | Counts match; the S2 extras are the Hjelmslev-arc papers, Maturo–Zannetti 2002 (doi 10.1080/09720529.2002.10697938, "Rédei blocking sets with two Rédei lines and quasigroups"), Mengyán's 2008 thesis (two records), two "MTA–ELTE GAC manuscripts" records and a risk-theory paper ("On Davidson's problem…", an index error). |
| Alon–Füredi 1989 (W2046223482): 7 citers; new = Czerwiński arXiv:2611.40105 | **VERIFIED** | The 7: Blokhuis–Markó–Szőnyi–Weiner 2610.41357, Nagy–Weiner 2605.23644, Czerwiński, Alon–Naor (1993 and 2002 versions), Alon–Zaks 1998, Bissacot–Doin. The Czerwiński abstract covers vertex-distinguishing edge colourings via nibble plus entropy compression, so it has no bearing. |
| Bissacot–Doin 2017 (W2766860801): 3 citers | **VERIFIED** | Wanless–Wood (SIDMA 2022), Achlioptas–Iliopoulos–Sinclair 2019, Iliopoulos thesis 2019 (OA type: dissertation). |

## 2. Items claimed as additions

| item | metadata | content claim | mark |
|---|---|---|---|
| Landman–Robertson, *Ramsey Theory on the Integers* 2nd ed., doi 10.1090/STML/073 | Crossref: AMS STML, 2014 | "no bearing" (meta only) | **VERIFIED** (metadata); bearing is a judgement and was not checked further |
| Füredi 1991, r-multihypergraphs | Crossref OK | no bearing (meta) | **VERIFIED** (metadata) |
| Czerwiński, arXiv:2611.40105 | arXiv: 2026-11-29, sole author | edge colourings | **VERIFIED**. Not new to the repo: the arXiv DOI is already in wave36_cites_ip/data/verify.json |
| Achlioptas–Iliopoulos–Sinclair, arXiv:1805.02026 | arXiv OK | BD17 cited only as an entropy-compression / backtracking example | **VERIFIED** (source: BD17 is cited at l.225 and in a commented-out paragraph, as "backtracking algorithms … uniform measure only") |
| Iliopoulos thesis 2019 | OpenAlex W2991590939, dissertation | same context | **VERIFIED** (metadata only, as stated) |
| Wanless–Wood, arXiv:2008.00775 / doi 10.1137/21m1421015 | OK | BD17 cited once in a list; no projective-plane statement | **VERIFIED** (source: the only cite is "See [BD17, DJKW16, …] for examples of the use of entropy compression"; "projective" occurs only in the BD17 bibitem title). Already in PRIOR_ART (lefttosolve2 row) by name: VERIFIED |
| Biró–Hamburger–Pór, arXiv:1402.5113 | arXiv/Crossref: **4 authors** (+ W. T. Trotter), Graphs Combin. 2015 | uses ISW91 only for d ≤ q√q+1 | **VERIFIED** (source l.381–386); author list in memo incomplete |
| Cherowitzo–Holder, arXiv:1206.0317 | arXiv OK | "index" = least number of lines covering the set (Beutelspacher–Eugeni 1985) | **VERIFIED** (source l.75). A set covered by 3 lines has a line with ≥ \|S\|/3 > q/3 points, so caps are Θ(q). "Near q" is loose but the conclusion holds. `new_to_repo: true` is inaccurate: the item is already in wave36_cites_ip/data (crawl_s2.json, verify.json). |
| Bruen–Silverman, Arcs and blocking sets I (Zbl 0472.51006) | zbMATH OK, LMS LN 49, 52–60 | tagged [rev] | **WRONG tag**: zbMATH has no review text for part I |
| Bruen–Silverman II (EJC 8 (1987) 351–356, Zbl 0638.51013) | zbMATH OK | only \|S\| ≥ q+1+√(2q) for non-square q (Blokhuis–Brouwer) | **VERIFIED** (review). Already listed in a wave-36 reference list (verify.json) |
| "Silverman is the S of ESS" (memo §2) | zbMATH author codes | ESS 1983 and Silverman–Stein 1992 are attributed to **Ruth** Silverman (`silverman.ruth`); Bruen–Silverman I/II to **Robert** Silverman (`silverman.robert`) | **WRONG** (per zbMATH disambiguation; both share "R. Silverman", and zbMATH lists SS80 under both codes) |
| Blokhuis, *Blocking sets in desarguesian planes*, Erdős-80 vol. 2 (1996) 133–155, Zbl 0849.51005 | zbMATH OK | survey of smallest blocking sets; review does not mention ESS | **VERIFIED** (review mentions only minimum sizes, complete arcs, partial spreads and multiple blocking sets). Whether the paper itself states the ESS problem is UNVERIFIED (not read) |
| Kiss–Szőnyi, *Finite Geometries* (CRC 2019), ch. DOIs 10.1201/9781315120072-6, -7 | Crossref: "Arcs, ovals and blocking sets"; "(k, n)-arcs and multiple blocking sets", 2019 | "most likely place for a current statement" | **VERIFIED** (metadata). The claim is a conjecture about unread content. Chapter -7 (and other chapter DOIs) are already in wave37_mine_blocking/data/oa_lookup.json; -6 is new |
| Bhowmick–Roche-Newton, *Counting arcs in F_q²*, arXiv:2209.03064, DCG 2024 (doi 10.1007/s00454-023-00622-w) | OK | containers, \|A(q)\| ≤ 2^{(1+o(1))q} | **VERIFIED** (abstract) |
| Zuanni 1993, Zbl 0807.51010 | zbMATH OK (1993, pp. 145–151) | blocking sets dually contained in a k-arc; conditions for containing known types | **VERIFIED** (review). "cap ≤ k−1" is not stated in the review; it is the elementary dual count (a line meets the set in the chords of the arc through one point: ≤ k−1 if the point is on the arc, ≤ k/2 otherwise). Already in wave36_keyword_sweep/data/candidates.json, so `new_to_repo: false` is right |
| Kim–Lund–Pham–Yoo, FFA 2023, doi 10.1016/j.ffa.2022.102149, Zbl 1516.51003 | OK | separate thresholds for ℓ-rich flats and m-blocking, no joint statement | **VERIFIED** (review lists events (i)–(iii) separately) |
| Salim 2025, Aziz 2004 (Crossref noise) | not re-queried | — | UNVERIFIED (irrelevant) |

## 3. Coverage gaps (memo §3)

- Semantic Scholar 429s: reproduced (several calls failed and needed back-off). VERIFIED.
- "Crossref offers no open forward-citation data": correct as a statement about cited-by. Crossref does expose
  open *reference lists*, and that is how the IP2001 and GS08 citations of Boros/AL85 were confirmed above.

## 4. STATUS-CHANGING items

None.
