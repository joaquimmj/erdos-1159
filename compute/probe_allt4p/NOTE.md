# Cost probe of the pruned all-t4 split (2026-12-08; not evidence)
`samples.py` draws 3 items per (open case, kept P0 type) of `../allt4p/mkcasep.py` (72 samples, seed 2026). `run.sh` solves
each twice with `kissat -n` (no proof), timeout SC = 1800 s: without and with `--t4set R` (R = the item's t4 set). Output
lines `PROBE case idx type pencil t Z R variant verdict seconds`. Used to choose PAR/SC and the order of the case runs.
Dispatch: `gh workflow run compute.yml -R joaquimmj/erdos-1159 --ref dev -f name=probe_allt4p -f chunks=36 -f tools=yes`.

## Result (run 48190274941, 36/36 jobs; `results_run_48190274941.txt`, 144 lines)
`--t4set` gives no speed-up (paired times within noise, sometimes slower); dropped for production (allt4q).
Mean kissat -n time of the UNSAT samples (variant none; 3 samples per type; TO = timeout at 1,800 s):
6-25 (5,0,3) 85 s; 7-25 (4,3,0) 111 s, (5,1,1) 54 s; 7-26 (4,2,1) 276 s, (5,0,2) 152 s; 7-27 (3,3,1) 1,297 s,
(4,1,2) 809 s; 8-27 (4,2,0) 422 s, (5,0,1) 223 s; 8-28 (4,1,1) 1,187 s, (3,3,0) 3 TO; 7-28 (4,0,3) 1 of 3 (958 s);
8-29 (4,0,2) 1 of 3 (1,499 s), (3,2,1) 3 TO; all samples of 8-30, 8-31, 9-30, 9-31, 9-32, 10-32, 10-33, 11-34: TO.
