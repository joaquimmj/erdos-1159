# Dispatching the proof regeneration (not done; for the maintainer)

Install once (a `workflow_dispatch` workflow must exist on the default branch to be dispatchable):

    cp compute/pg13_final/proof_archive/regen_proofs.yml .github/workflows/regen_proofs.yml
    # commit on main (and on dev), push

Each job runs one chunk (`items j with j % chunks == chunk`) with a time budget of 17,500 s; items not started within
the budget are listed as `NOT-STARTED` in the job summary and must be re-dispatched with `only=`.  At most 256 jobs
per dispatch.  Chunk counts below aim at <= 3 runner-h per job and <= 5 GB per artifact.

## Tier 1 (stored)

    gh workflow run regen_proofs.yml --ref dev -f family=T3    -f chunks=16 -f store=drat -f keep=1 -f zl=19 -f par=4 -f retention_days=30
    gh workflow run regen_proofs.yml --ref dev -f family=B627  -f chunks=4  -f store=drat -f keep=1 -f zl=19 -f par=4 -f retention_days=30
    gh workflow run regen_proofs.yml --ref dev -f family=B825C -f chunks=12 -f store=drat -f keep=1 -f zl=19 -f par=4 -f retention_days=30
    gh workflow run regen_proofs.yml --ref dev -f family=B825P -f chunks=1  -f store=drat -f keep=1 -f zl=19 -f par=4 -f retention_days=30
    gh workflow run regen_proofs.yml --ref dev -f family=T4    -f chunks=2  -f store=drat -f keep=1 -f zl=19 -f par=4 -f retention_days=30

## Tier 2 (stored, optional)

    gh workflow run regen_proofs.yml --ref dev -f family=B739 -f chunks=64  -f store=drat -f keep=1 -f zl=19 -f par=4 -f retention_days=30
    gh workflow run regen_proofs.yml --ref dev -f family=B826 -f chunks=128 -f store=drat -f keep=1 -f zl=19 -f par=4 -f retention_days=30

## Tier 3 (hash-only)

    gh workflow run regen_proofs.yml --ref dev -f family=BLX928  -f chunks=256  -f keep=0 -f par=4
    for r in 0-255 256-511 512-767 768-1023; do
      gh workflow run regen_proofs.yml --ref dev -f family=BLX1031 -f chunks=1024 -f only=$r -f keep=0 -f par=4
    done
    for r in 0-255 256-511 512-767 768-1023 1024-1279 1280-1535 1536-1791 1792-2047; do
      gh workflow run regen_proofs.yml --ref dev -f family=C -f chunks=2048 -f only=$r -f keep=0 -f par=2
    done

A single route-C case can be run (and stored, if small) with `-f family=C:7-25` etc.

## Cost and size

| family | jobs | est. runner-h (band) | artifact total (zstd -19) | per artifact |
|---|---:|---:|---:|---:|
| T3 | 16 | 48 | 15.6 GB (13.1-25.7) | ~1.0 GB |
| B627 | 4 | 8 | 2.9 GB (1.8-16.6) | ~0.7 GB |
| B825C | 12 | 31 | 12.3 GB (10.3-45.8) | ~1.0 GB |
| B825P | 1 | <0.1 | 0.12 MB | - |
| T4 | 2 | 3 | 1.12 GB (measured) | 0.56 GB |
| B739 | 64 | 148 | 77 GB (63-131) | ~1.2 GB |
| B826 | 128 | 327 | 143 GB (126-216) | ~1.1 GB |
| BLX928 | 256 | 743 | manifests only (~0.2 GB) | - |
| BLX1031 | 1,024 | 2,596 | manifests only | - |
| C | 2,048 | ~5,600 (logged 5,597 h; par=2) | manifests only (~0.1 GB) | - |

Runner-h are logged times times the measured overhead of DRAT -> LRAT conversion and the two LRAT checkers.
Tier 1: ~90 runner-h, ~32 GB; tier 2: ~475 runner-h, ~220 GB; tier 3: ~9,000 runner-h.

Collect: `gh run download <run-id> -D store/` for every run before `retention_days` expires; then run
`verify_stored.sh` on any downloaded chunk and merge `manifest.tsv`/`SHA256SUMS` (the workflow's `manifest` job does the
merge for one dispatch).
