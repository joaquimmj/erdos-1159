# arXiv submission kit (paper/paper.tex)

Build: `bash paper/arxiv/make_arxiv.sh` (from the repository root). It writes `paper/arxiv/build/main.pdf` and
`paper/arxiv/arxiv-upload.tar.gz`. The arXiv version is the same source with `\def\ARXIV{}` on the first line:
short abstract, no "working draft" subtitle, and the hand-off section kept as "Detailed state of the computations"
without the workflow notes and the to-do list. The repository PDF (`paper/paper.pdf`) is unchanged by this.

## Metadata to paste
- Title: Blocking sets of small line intersection in PG(2,11) and PG(2,13): counting certificates, symmetry, and SAT reductions with DRAT-checked cases
- Authors: Joaquim Manji-Jung
- Abstract: `paper/arxiv/abstract.txt` (plain text, under the 1,920-character limit)
- Comments: 21 pages. Code, certificates and logs: https://github.com/joaquimmj/erdos-1159
- Primary category: math.CO; cross-list: cs.DM
- MSC class: 51E21, 05B25, 68V15
- License: CC BY 4.0 (recommended for a preprint that others should be able to reuse)

## Checklist before upload
1. Same-day novelty check (erdosproblems.com/1159 and forum, arXiv "blocking set" new listings, plasma-ai/erdos,
   quantavane, erdosproblemaday, teorth/erdosproblems). Update the abstract if a case closed since.
2. Recompute the case count in the abstract and in Table "Status at this version" from `results/q13_cap4_status.md`.
3. Every reference checked against the source (the bibliography marks the few that are not).
4. Run `make_arxiv.sh`, read the whole PDF once, then upload the archive and check arXiv's own preview.
