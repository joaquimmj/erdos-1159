# arXiv submission kit (paper/pg13_short/main.tex)

Build: `bash paper/arxiv/make_arxiv.sh` (from the repository root). It copies the short version
`paper/pg13_short/main.tex` and its section files into `paper/arxiv/build/`, adds the extended version
`paper/pg13/main.pdf` as the ancillary file `anc/pg13_extended.pdf`, compiles (three passes) to
`paper/arxiv/build/main.pdf`, and writes `paper/arxiv/arxiv-upload.tar.gz`.

Two versions are kept in the repository: `paper/pg13_short/` (the paper, for arXiv and journals) and `paper/pg13/`
(the extended version, with all per-case data, hashes, commands and tests, cited by the short one). The earlier draft
`paper/paper.tex` (PG(2,11) and PG(2,13)) is superseded and is not the version to submit.

## Metadata to paste
- Title: The plane PG(2,13) has no cap-4 blocking set: c(PG(2,13))=5
- Authors: Joaquim Manji-Jung
- Abstract: `paper/arxiv/abstract.txt` (plain text, under the 1,920-character limit)
- Comments: 46 pages; extended version (133 pages) as ancillary file. Code, certificates and logs: https://github.com/joaquimmj/erdos-1159
- Primary category: math.CO; cross-list: cs.DM
- MSC class: 51E21, 05B25, 68V15
- License: CC BY 4.0 (recommended for a preprint that others should be able to reuse)

## Checklist before upload
1. Same-day novelty check (erdosproblems.com/1159 and forum, arXiv "blocking set" new listings, plasma-ai/erdos,
   quantavane, erdosproblemaday, teorth/erdosproblems).
2. Page counts in "Comments" equal to those of `build/main.pdf` and `paper/pg13/main.pdf`.
3. Every reference checked against the source (the bibliography is complete as of 2026-12-20).
4. Run `make_arxiv.sh`, read the whole PDF once, then upload the archive and check arXiv's own preview.
