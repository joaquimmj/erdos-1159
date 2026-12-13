# PG(2,13) archive staging (text files only)

Copies of the small text files from `compute/pg13_final/zenodo/`, which is git-ignored because
the staged bundle (proofs, about 7.9 GB) is too large for the repository.

- `paper_updates.tex`: 18 proposed replacements for `paper/pg13`; NOT applied to the paper.
- `CHECKLIST_PUBLISH.md`: steps before any archive upload; nothing has been uploaded.
- `SHA256SUMS`: hashes of the staged bundle files.
- `make_bundle.sh`, `manifest.py`: regenerate the bundle from `compute/pg13_final/proof_archive/`.
