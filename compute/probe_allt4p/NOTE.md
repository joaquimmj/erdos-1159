# Cost probe of the pruned all-t4 split (2026-12-08; not evidence)
`samples.py` draws 3 items per (open case, kept P0 type) of `../allt4p/mkcasep.py` (72 samples, seed 2026). `run.sh` solves
each twice with `kissat -n` (no proof), timeout SC = 1800 s: without and with `--t4set R` (R = the item's t4 set). Output
lines `PROBE case idx type pencil t Z R variant verdict seconds`. Used to choose PAR/SC and the order of the case runs.
Dispatch: `gh workflow run compute.yml -R joaquimmj/erdos-1159 --ref dev -f name=probe_allt4p -f chunks=36 -f tools=yes`.
