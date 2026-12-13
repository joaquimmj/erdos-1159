# Barriers note (draft, 10 Dec 2026)

Draft research note *Barriers for bounded-cap blocking sets in projective planes* (Erdős problem #1159).
Author line: Joaquim Manji Jung, Paris. Status: draft, not for circulation. It does **not** solve #1159.

## Files
- `barriers.tex`: the note (single file, `thebibliography`, no external .bib).
- `barriers.pdf`: compiled version (19 pages).
- `witnesses/`: three witness files added for Table 1 (checked with `src/verify.py` and a second line-enumeration script):
  - `PG2_5_cap4_9pts.txt`: cap 4, 9 points (decoded from `notes/research/2026-12-09_wave1_A03_A11_A13/A11/cap4_p5.txt`);
  - `PG2_23_cap5_56pts.txt`: cap 5, 56 points (Singer-orbit set, A13 counter-data);
  - `PG2_29_cap5_78pts.txt`: cap 5, 78 points (Singer-orbit set, A13 counter-data).

Build: `pdflatex -interaction=nonstopmode barriers.tex` (run three times for the table of contents and references).
It compiles with TeX Live 2023 with no LaTeX warnings, no overfull boxes and no errors.

## Sections
1. Introduction (what is known, conventions, list of unread sources, provenance of corrections)
2. Notation and standard equations
3. Amplification and the shape of an answer (standard / folklore; Stein covering argument)
4. Definable and order-based constructions (ring-definable families, sketched; band lemma, full proof;
   o-minimal families, now a *Proposition* with a sketched proof; rank-2 Bohr sets; Bohr results stated without proof)
5. Random and generic constructions (random linear subhypergraph, constant e; strongly Rayleigh measures, constants 2e
   and e; all three theorems sketched)
6. Counting at small caps (cap-K identity and window, folklore; defect lines; arcs in cap-4 sets; three intersection
   numbers, now proved)
7. Fixed configurations and the sporadic examples (tight-root principle, folklore; pair counting; Hesse/Klein/icosahedral
   sets as computational observations)
8. Upper bounds for small primes (table for p <= 79, with credits to plasma-ai, quantavane, BI93, IP01, BBW03)
9. What remains open

## Inclusion rule
Only results classified SOLID in the research memos (`notes/research/2026-12-*/memo.md`), or SOLID after the
corrections listed there, are included. Corrections applied in the text:
- band lemma: "equals the union of" with bands contained in [0,p)^2 (the version "intersected with [0,p)^2" had a gap:
  a band sticking out of the box need not be thin); Remark 4.4 explains both conditions;
- Bohr sets: the W3-bohr results (m = 2 gives cap >= sqrt(p-|E|); fixed rank r gives p^{2/(r+1)}/2140; non-parallel
  frequencies give (2-o(1)) ln p / ln ln p) are stated without proof in Remark 4.7, the withdrawn "no sub-logarithmic
  regime" claim is not used, and the open class is restricted accordingly;
- strongly Rayleigh theorems: Lemma 5.5 with the convexity fix; sharpness of Theorem 5.7 only sketched (Remark 5.8);
- pair counting with the factor |T|; Klein-101 E values per prime; tight-root corollary with two orders;
- arc bound with 4D/(s+2);
- K21 is no longer called a reduction of a characteristic-0 Klein configuration (only stabiliser order 168 checked).

Statements with full proofs: Theorem 3.1, Corollary 3.2, Lemma 4.3 (band lemma), Corollary 4.6, Lemma 5.3, Corollary 5.4, Lemma 5.5,
Proposition 6.1, Corollary 6.2, Theorem 6.4, Theorem 6.6, the three-intersection-numbers remark after it,
Propositions 7.1 and 7.3, Corollary 7.2.
Proof sketches only (labelled "proof sketched" in the statement headers): Theorem 4.1, Proposition 4.5, Theorem 5.1,
Theorems 5.6 and 5.7, and the sharpness remarks. Remark 4.7 (Bohr) is stated without proof.

## Sources
- Memos: `notes/research/2026-12-09_wave1_A01_A16_E02/memo.md` (A01),
  `2026-12-09_wave1_B01_B05_C01/memo.md` (B05), `2026-12-09_wave1_A03_A11_A13/memo.md` (A03 T1, A13 witnesses),
  `2026-12-10_wave1_A02_A05_A06_A15/memo.md` (A02 T1), `2026-12-10_wave2_eK_bulk/memo.md` (amplification, witnesses),
  `2026-12-10_wave2_footprint_nondefinable_pencil/memo.md` (W2-nondefinable, W2-pencil),
  `2026-12-10_wave3_sporadic_bohr/memo.md` (W3-sporadic, W3-bohr), `2026-12-10_wave3_supersat4/memo.md`
  (cap-K identity), `2026-12-10_wave4_steiner/memo.md` (LP evidence, uncertified), `2026-12-10_wave4_upper_sweep/memo.md`
  (W4 witnesses).
- Prior art and credits: `PRIOR_ART.md`, `docs/dossier/erdos1159_dossier_2026-12-09/data/known_values.csv`,
  `docs/dossier/erdos1159_dossier_2026-12-09/archive/plasma_index.md` (Singer table) and `plasma_identities.md`.
- Bibliographic data: `docs/dossier/erdos1159_dossier_2026-12-09/10_READING_LIST.md`, `PRIOR_ART.md`, and the
  bibliography of `paper/paper.tex`.

## Checks done
- All 22 witness files in Table 1 (19 under `notes/research/`, 3 under `witnesses/`) pass
  `python3 src/verify.py FILE p C` from the repo root (blocking, cap, size; spectra as in Remark (1) of Section 8).
- The p = 101 rank-3 Bohr example (1473 + 3 points, cap 30) was recomputed.
- The finite range 16 <= n <= 42 in Theorem 6.6 was checked numerically (the bound is < n+1 for 16 <= n <= 5000).
- The small-q cases of the defect-line theorem (q in {2,4,5,7,8}, s > 3q) were re-checked by a short computation.

## Open TODOs (as `% TODO` comments in the bibliography of `barriers.tex`)
1. [ADGMS] arXiv:2610.13042: title not recorded.
2. [AGY23] DCC 91 (2023): title not recorded.
3. [AL85] Abbott-Liu: title and initials not confirmed.
4. [Alon] note: date/status not recorded; re-read (explicit constant? method description).
5. [BBL09]: check volume and pages against the journal.
6. [BBW03]: check data; read Section 5.
7. [BI93] Béres-Illés: not read; read before circulation.
8. [Blo94]: check page numbers.
9. [Bo88] Boros: not seen; title and journal data via Szőnyi's survey, to confirm.
10. [Ca22] arXiv:2209.01499: authors and title not recorded.
11. [En21] Entin: check which theorem of [AGY] (3.1 or 3.2) restates it.
12. [GS08] Gács-Szőnyi: not read; likely prior source for Section 3.
13. [GT13]: check volume and pages.
14. [Gr68] Green: re-check the wording of the commentary before quoting it.
15. [Hir83]: check pages.
16. [IP01] Illés-Pisinger: read the tables before circulation.
17. [ISW91]: not seen; check title, journal, pages.
17a. [Kl79] Klein 1879: data from memory; check pages.
17b. [PP14] Pemantle-Peres: data from memory; check volume and pages.
18. [plasma]: add exact page paths and commit.
19. [repo]: before circulation, point to a cleaned witness-only directory (witness files + `src/verify.py`).
20. [St74] Stein: check pages.
21. [Sz92]: confirm title.
22. [Sz92s] Szőnyi survey: not seen directly; check title and pages.
23. [TS] Tallini Scafati: precise reference needed.
24. [Ug88] Ughi: title not recorded.
25. [vdD89] van den Dries: check pages.

Other TODOs (not in the .tex):
- AGY eq. (3.1): compare the skew-line density (derangement form used in the note) with the original.
- `ref_W3-sporadic_1/g.py` (I31 collineation check) hardcodes scratch paths; make it runnable from the repo.
- `A01/skew.py` only runs p <= 61; the note now quotes only p = 31, 61.
- The constants of the band lemma (8192 M^2, the V-dependence) are not in the memos; they were re-derived twice but a
  further independent check is advisable.
- Hygiene before the source is shared: strip all `% TODO` lines; the cited repository contains process notes
  (memos, `ref_*` directories, dossier prompt files), and the note still cites one script under `ref_W3-sporadic_1/`.
- Consider adding the three files in `witnesses/` to the repository proper (they are untracked here).

Before any circulation: read BI93, the Illés-Pisinger tables, BBW03 §5, Gács-Szőnyi 2008, Alon's note and Boros
1988, which may already contain some of the statements or table values.
