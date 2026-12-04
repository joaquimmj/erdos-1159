# Level-2 catalogue of the open q = 13 items (GitHub Actions run 47380100182)

`compute/l2cat` ran all 208 open (case, t4) items: full certified level-1 enumeration of the integer type vectors x,
level-2 LP Farkas certificates where they exist, and the exact verifier `verify_l2bb.py` on the runner
(Lemma P / Δ filters for s ≤ 25 only; they are provably vacuous for s ≥ 26).

**Result: no t4 value is excluded.** 54 items finished with survivors listed (every SURV line is an integer type
vector that passes level 2, exactly verified), 129 hit the per-item time limit (enumeration too large), and 25 were
not run because 3 jobs reached the 6 h limit. Survivor hashes for 6-24/35, 6-24/36, 7-24/33, 7-24/40 and 6-25/35
equal those of earlier local runs. `items.txt` has the ITEM lines; `catalogue.txt.gz` has the ITEM, SURV and SURVHASH
lines (SURV k-s-t4 i q:c,... gives the count c of type index q in the type list of `l2bb.setup(k,s,t4)`).

So linear level-2 counting cannot close any of the 24 cases on its own; the survivor lists are input for stronger
methods (SAT with type restrictions, level 3, structural lemmas).

| case | t4: S = survivors listed, T = timeout, - = not run (job limit) |
|---|---|
| 6-24 | 35S 36S |
| 7-24 | 33S 35S 36T 37T 38T 39S 40S |
| 6-25 | 35S 36S 37- |
| 7-25 | 35S 36T 37T 38T 39T 40T 41T 42T 43S |
| 8-25 | 35S 36T 37T 38T 39T 40T 41- 42T 43T 44S |
| 7-26 | 36- 37S 38T 39T 40T 41T 42T 43T 44T 45T |
| 8-26 | 36S 39T 40T 41T 42T 43T 44- 45T 46T 47S 48- |
| 6-27 | 39S 40S |
| 7-27 | 40S 41S 42T 43T 44T 45T 46T 47T |
| 8-27 | 39S 40S 41T 42T 43T 44- 45T 46T 47T 48- 49T 50T 51S 52S |
| 7-28 | 44S 45T 46T 47T 48T 49T |
| 8-28 | 45T 46T 47T 48T 49T 50- 51T 52T 53T 54- 55S 56S |
| 9-28 | 45T 46T 47T 48T 49T 50T 51T 52T 53T 54T 55T 56S |
| 8-29 | 48S 49- 50T 51T 52T 53- 54T 55T 56T 57T 58T |
| 9-29 | 48S 49T 50T 51- 52T 53T 54T 55T 56T 57T 58- 59T 60T 61S |
| 8-30 | 54- 55S 56T 57T 58T 59T 60T |
| 9-30 | 53S 54S 55- 56T 57T 58T 59T 60T 61T 62- 63T 64T 65S 66- |
| 8-31 | 60S 61S 62S |
| 9-31 | 60S 61T 62T 63T 64T 65- 66T 67T 68T 69T |
| 10-31 | 60S 61T 62- 63T 64T 65T 66- 67T 68T 69T 70S 71S |
| 9-32 | 66S 67S 68T 69- 70T 71T 72T |
| 10-32 | 66S 67S 68T 69- 70T 71T 72T 73- 74T 75T 76S 77S |
| 10-33 | 74S 75S 76S 77T 78- 79T 80T 81S 82S |
| 11-34 | 82S 83S 84- |
