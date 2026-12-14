# Checklist before publishing the Zenodo record

**Nothing has been uploaded.**  No Zenodo, DataCite or GitHub API was called, no workflow was dispatched, and nothing
was committed or pushed.  Everything is local, in `compute/pg13_final/zenodo/` (excluded from git by
`.git/info/exclude`, as is all of `compute/pg13_final/`).

## Contents of this directory

| file | role |
|---|---|
| `.zenodo.json` | draft metadata (title, creator, licence, keywords, related identifiers, description) |
| `README_ARCHIVE.md` | the record's README: what each file proves, how to re-check, what is still trusted |
| `make_bundle.sh`, `manifest.py` | deterministic assembly of the record from the repository; manifests and checksums |
| `staging/upload/` | the files to upload (built at commit `c3c887e9bad5904ba50fa0e2e563e532269824eb`), about 8.4 GB |
| `staging/paper/` | copy of `paper/pg13` (tracked files: sources, PDF, `checks/`; no build files or review notes) |
| `staging/proofs_extra/` | the LRAT proof of cube F=0/index 0 of 6-27, t4 = 40 (the only kept copy of this proof) |
| `paper_updates.tex`, `check_paper_updates.py` | proposed exact edits of `sec_09`, `app_A` and `main.tex`; checker |
| `staging/paper_patched/` | the paper with those edits applied (copy only; it compiles with no undefined references) |

## Decisions for the author

1. **Licence.**  The repository has no LICENSE file.  Proposal: CC-BY-4.0 for the paper, data, certificates, logs and
   proofs; MIT for the programs.  Zenodo takes one licence per record, so either choose one (`.zenodo.json` says
   `cc-by-4.0` and states the split in `notes`), or add a `LICENSE` file to the repository (and to
   `erdos-1159-src.tar.gz`) with the MIT terms for code, or make two records (software and dataset).
2. **Upload type.**  Draft: `dataset`.  Alternative: `software`, or two records linked by `isSupplementTo`.
3. **Creator name.**  Draft: `"name": "Joaquim Manji Jung"`, affiliation `Paris`.  Zenodo expects `Family, Given`;
   decide which part is the family name (e.g. `Manji Jung, Joaquim` or `Jung, Joaquim Manji`).  Add an ORCID if you
   have one.  No email address is in any file.
4. **Versioning and DOI.**  Use a reserved DOI (Zenodo "Reserve DOI" in the upload form) so that the paper can cite
   it before publication; put it into `\bibitem{zenodo}` (edit M1 of `paper_updates.tex`) and into the paper's
   Appendix A.  Later versions (for example after the tier-1 proof dispatch) become new versions of the same concept DOI.
5. **Which commit.**  `staging/upload/` was built at `c3c887e9`.  The branch has moved since (`162fa26` and later, with
   no change under `compute/`, `src/`, `results/` or `paper/` at the time of the build).  Rebuild at the commit you
   publish: `bash compute/pg13_final/zenodo/make_bundle.sh <commit>`.
6. **Commit the hardening material?**  `compute/pg13_final/` is untracked (excluded in `.git/info/exclude`).  The paper
   edits cite paths under it, so either commit `c724_t38/`, `c627_t40/` and `proof_archive/` (without `store/`, which is
   gitignored, and without the `review.md` files if they are internal), or cite them only as files of the archive.
7. **Disclosure in archived files.**  The source snapshot contains, unchanged from the repository, 19 files that state
   that some reviews were done by programs with "no human referee", e.g. `ENCODING.md` §20.5,
   `compute/c724_t39/NOTE.md` §7, `compute/c826_all/NOTE.md`, `compute/lemmaT25/RESULTS.md`, and `PRIOR_ART.md` (which
   describes other projects).  Decide whether this wording is what you want in a public record; nothing was edited.
8. **Sample proofs.**  `pg13-proofs-SAMPLE.tar` (6.4 GB) holds 47 proofs of a stratified size sample; it can be dropped
   to make the record smaller (the paper edit S3 then needs its sample sentence removed).

## Fixes needed before upload

1. **Wrong formula size in the 6-27 material.**  `c627_t40/README.md` §4 (line 80) and `c627_t40/paper_snippet_627.tex`
   (line 20) say 282,711 variables and 4,896,559 clauses.  The certified formulas have `p cnf 274092 4880335`
   (re-checked: `gen640.py 0 --cube2 0` gives this header and CNF sha256 `97e38726…`).  Correct both files, then
   rebuild `pg13-hardening.tar.gz` with `make_bundle.sh`.  `README_ARCHIVE.md` and `paper_updates.tex` already use the
   correct numbers.
2. `c627_t40/accept640.py` does not check the logged tool lines (pinned checker commits and source hashes), and rejects
   the 3-field `NOT-STARTED` lines written by `c627_t40/run.sh` as malformed.  Only relevant before any full run is
   accepted; not blocking for the archive.
3. `proof_archive/store/SAMPLE` has no `tools.txt`; its `manifest.tsv` marks the 7 B739/B826 rows `FAIL` (they are
   drat-trim-only, not kept).  Consider a one-line note in the chunk or in the README (done in `README_ARCHIVE.md` §2.3).
4. `proof_archive/{regen_item,regen_chunk,sample_item,verify_stored}.sh` use `${TMPDIR:-/tmp}` as a default; left as
   is because the stored chunks' `tools.txt` pins their hashes.
5. `proof_archive/regen_proofs.yml` (not installed): its time budget (17,500 s plus 7,200 s per tool) can exceed the
   355-minute job limit, and it runs `apt-get install` without `apt-get update`.  Fix before any dispatch.
6. Apply `paper_updates.tex` (check with `python3 -I compute/pg13_final/zenodo/check_paper_updates.py`), make the edits
   outside sec_09/app_A listed at its end (sec_07, sec_08), rebuild `main.pdf`, fill `XXXX` and `COMMIT-XXXX`.

## Manual publishing steps (in this order)

1. Make the decisions above; apply the fixes; commit what is to be committed; note the commit id.
2. `bash compute/pg13_final/zenodo/make_bundle.sh <commit>`; then in `staging/upload/`: `sha256sum -c SHA256SUMS`
   and `python3 -I manifest.py --check .` (prints `MANIFEST-CHECK OK`).
3. Optionally re-check before upload (README_ARCHIVE.md §3): `c724_t38/run.sh` (seconds), `verify_stored.sh` on
   `B825P_0of1` (minutes).
4. On zenodo.org (logged in): New upload; reserve the DOI; upload the files of `staging/upload/` (about 8.4 GB in 15
   files; the web form accepts files up to 50 GB per record); fill the form from `.zenodo.json` (or upload through the
   API with that JSON as metadata, if you choose to); check title, creator, licence, keywords, related identifiers.
5. Put the reserved DOI into the paper (edit M1, Appendix A), rebuild the PDF; if the PDF changed, rebuild the bundle
   and replace `pg13-paper.pdf`, `pg13-paper-src.tar.gz` and `SHA256SUMS` in the draft.
6. Preview the record; publish.  Publishing is irreversible (files cannot be changed afterwards; only new versions).
7. Optionally link the GitHub repository (README) to the DOI.

## Not done (and why)

- The tier-1 proof regeneration (T3, B627, B825C stored; about 90 runner-hours) was not dispatched; commands in
  `proof_archive/DISPATCH.md`.  If it is run later, publish its artifacts as a new version (they may need a second
  record: estimate 31 GB, band 25-88 GB).
- The 8,237 remaining cubes of 6-27, t4 = 40 were not run (about 2,300 core-hours); command in `c627_t40/README.md`.
- No second checker for the kissat proofs of 7-24 (t4 = 39) and 8-26.
