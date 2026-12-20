# arXiv submission kit (paper/pg13/main.tex)

Build: `bash paper/arxiv/make_arxiv.sh` (from the repository root). It copies `paper/pg13/main.tex` and its section
files into `paper/arxiv/build/`, compiles them (three passes) to `paper/arxiv/build/main.pdf`, and writes
`paper/arxiv/arxiv-upload.tar.gz`. The source is uploaded unchanged; the repository PDF (`paper/pg13/main.pdf`) is
not touched. The earlier draft `paper/paper.tex` (PG(2,11) and PG(2,13)) is superseded by `paper/pg13/` and is not
the version to submit.

## Metadata to paste
- Title: The plane PG(2,13) has no cap-4 blocking set: c(PG(2,13))=5
- Authors: Joaquim Manji-Jung
- Abstract: `paper/arxiv/abstract.txt` (plain text, under the 1,920-character limit)
- Comments: 133 pages. Code, certificates and logs: https://github.com/joaquimmj/erdos-1159
- Primary category: math.CO; cross-list: cs.DM
- MSC class: 51E21, 05B25, 68V15
- License: CC BY 4.0 (recommended for a preprint that others should be able to reuse)

## Checklist before upload
1. Same-day novelty check (erdosproblems.com/1159 and forum, arXiv "blocking set" new listings, plasma-ai/erdos,
   quantavane, erdosproblemaday, teorth/erdosproblems).
2. Page count in "Comments" equal to that of `build/main.pdf`.
3. Every reference checked against the source (the bibliography is complete as of 2026-12-20).
4. Run `make_arxiv.sh`, read the whole PDF once, then upload the archive and check arXiv's own preview.
