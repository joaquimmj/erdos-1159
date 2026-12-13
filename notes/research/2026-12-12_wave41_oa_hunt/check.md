# Check of the wave-41 memo (open-access hunt), 2026-12-13

Method: every bibliographic and content claim was re-queried independently (Crossref, OpenAlex, zbMATH Open API,
Semantic Scholar; `scripts/check_w41.sh`, output in an uncommitted cache). Reachability claims were re-tested once.
The Blokhuis 1998 notes (legally public at cage.ugent.be) were re-read outside the repo; no text is stored here.
Labels: VERIFIED / UNVERIFIED / WRONG.

**Verdict: no STATUS-CHANGING item.** Nothing found gives a value, bound, conjecture or status statement for c(Π).
The memo is accurate. Two nuances below (BST05 term use, DIKU identity of the CiteSeerX record) should be worded
more carefully.

## 1. Bibliographic data

| paper | check (Crossref + OpenAlex + zbMATH/S2) | verdict |
|---|---|---|
| IP01: T. Illés, D. Pisinger, *Upper bounds on the covering number of Galois-planes with small order*, J. Heuristics 7(1) (2001) 59–76, doi 10.1023/A:1026517829321 | Crossref, OpenAlex W2130964243, S2 (citationCount 2), zbMATH 0967.90082 (review withheld: "contents unavailable due to conflicting licenses"; keywords include "covering number of finite projective planes") | VERIFIED |
| SGW03: Szőnyi, Gács, Weiner, *On the spectrum of minimal blocking sets in PG(2,q)*, J. Geom. 76 (2003) 256–281, doi 10.1007/s00022-003-1702-2 | Crossref, OpenAlex W158588660 | VERIFIED |
| GS08: Gács, Szőnyi, *Random constructions and density results*, DCC 47 (2008) 267–287, doi 10.1007/s10623-007-9149-3 | Crossref (online 2007-11-27, vol. 47, issues 1–3), OpenAlex W2074069969 (year 2007 = online date) | VERIFIED |
| BST05: Boros, Szőnyi, Tichler, *On defining sets for projective planes*, Discrete Math. 303 (2005) 17–31, doi 10.1016/j.disc.2004.12.015, Zbl 1086.51008 | Crossref, OpenAlex W2037488180, zbMATH 2242135 | VERIFIED |
| Kahn, *On a problem of Erdős and Lovász II: n(r)=O(r)*, JAMS 7(1) (1994) 125–143, doi 10.1090/S0894-0347-1994-1224593-5, Zbl 0792.05080; JSTOR doi 10.2307/2152722 | Crossref, OpenAlex W2908483388 (second location 10.2307/2152722), zbMATH 493403 | VERIFIED |
| Blokhuis, *Blocking sets in projective and affine planes*, notes for the intensive course, Ghent, April 14–24, 1998 (cage.ugent.be/geometry/notes/intensive1998/blo.ps, 19 pp.) | file header and title page re-read | VERIFIED (new to the repo) |
| BI93 already read in full (PRIOR_ART seventh pass, real-j.mtak.hu/456) | PRIOR_ART.md, seventh pass | VERIFIED |

## 2. Open-access status and locations

| claim | verdict |
|---|---|
| IP01, SGW03, GS08 closed at publisher; BST05 and Kahn 1994 bronze (ScienceDirect PDF; ams.org PDF) | VERIFIED (OpenAlex `open_access`; S2 agrees for IP01). Unpaywall not re-queried (needs a real e-mail); OpenAlex gives the same URLs. |
| OpenAlex locations: IP01 → researchprofiles.ku.dk + CiteSeerX 10.1.1.11.6355 (both `submittedVersion`); SGW03 → eprints.sztaki.hu/5122; GS08 → /5644; BST05 → /4026 + Rutgers repository | VERIFIED |
| `any_repository_has_fulltext = false` for all five | VERIFIED |
| CiteSeerX 10.1.1.11.6355 is new to the repo | VERIFIED (no earlier mention in PRIOR_ART or memos) |
| CiteSeerX record "is the DIKU technical report 97-13" | **UNVERIFIED** (inference). OpenAlex only says `submittedVersion` with no title or report number; CiteSeerX itself is not reachable. Plausible, since DIKU TR 97-13 is the known preprint (PRIOR_ART row), but not shown. |
| ams.org and ScienceDirect return a bot challenge instead of the PDF | VERIFIED (both HTTP 403 with an HTML page, 2026-12-13) |
| citeseerx, researchprofiles.ku.dk, eprints.sztaki.hu unreachable | VERIFIED (proxy refusal / no connection) |
| Other blocked hosts (ELTE, renyi.hu, Springer login, CORE, HAL, S2 snippet search, scholar.archive.org rate limit) | not re-tested (access-log claims; consistent with earlier waves) |

## 3. Content claims

| claim | verdict |
|---|---|
| BST05 review: defining set = set of lines contained in only one projective plane; every plane of sufficiently large order q has one of size ≤ 22 q log q; PG(2,q) has one of size ≤ 5 q √(q log q); sharpens Kahn 1992; keywords projective plane, dense set, saturated set, defining set | VERIFIED (zbMATH 1086.51008, verbatim content). The review also credits an improvement over Gray–Hamilton–O'Keefe 1997 and cites Kovács 1992 (not mentioned in the memo; harmless). |
| BST05 review mentions neither c(Π) nor "covering number" | VERIFIED |
| "so the wave-36 guess that BST05 uses the term is not supported" | **Overstated.** The wave-36 check said only that OpenAlex full-text search returns BST05 for "covering number", and left the meaning UNVERIFIED. Re-run today: OpenAlex full-text search `"covering number" "projective plane"` still returns BST05 and also Kahn 1994. So both full texts very likely contain the phrase. Because BST05 builds on Kahn's random-lines method, the likely meaning is the hypergraph cover number τ (Kahn's sense), not c(Π). Correct wording: "the term very likely occurs in the full text (OpenAlex index), most probably in the τ sense; the review gives no sign of c(Π)". |
| Kahn 1994 review: n(r) = O(r) is the least size of an r-uniform intersecting hypergraph with cover number r; earlier O(r log r) (Kahn 1992) needed a projective plane of order r − 1; lower bound n(r) ≥ 8r/3 − 3; proof "involved and nonconstructive" | VERIFIED (zbMATH 0792.05080) |
| Kahn 1994 review says nothing about bounded line intersections | VERIFIED |
| Blokhuis 1998: survey of sizes, Rédei type, spectrum (Bruen–Silverman for q = 9), complement of a t-fold blocking set = set meeting every line in ≤ k points ((n,k)-arcs) | VERIFIED |
| Blokhuis 1998 does not mention Erdős's question, Erdős–Silverman–Stein or "covering number" | VERIFIED. "Erdős" occurs only in a reference title ("Paul Erdős is Eighty"); no Silverman–Stein; no "covering". Note: the notes do cite Illés–Szőnyi–Wettl 1991 ([30]), but only for spectrum constructions (sizes 25, 26 in PG(2,9)) and strong representative systems, not for its bounded-intersection (cap 5/6) results. Weak negative evidence, as the memo says. |
| IP01 forward citations: only SGW03 and GS08 | VERIFIED (OpenAlex `cites:W2130964243` = 2; S2 citationCount 2) |
| "No value, bound, conjecture or status statement for c(Π) in any source read in this wave" | VERIFIED for the sources re-read (two reviews, Blokhuis notes) |

## 4. Repo-hygiene points
- No absolute paths in the directory. The memo's "[F, read in scratch]" refers to a working copy outside the repo; harmless, could read "[F, read outside the repo]".
- `data/oa_locations.json` holds the two zbMATH review texts verbatim. They are short reviews (zbMATH Open, CC BY-SA), not full texts, and are cited with their Zbl numbers. Acceptable under the rule, but they could be cut to summaries if a strict reading is wanted.
- No third-party full text stored (checked: only memo, JSON metadata, scripts).

## 5. STATUS-CHANGING
None. No known proof, no bound for primes, no counterexample to the repo's beliefs.
