# Level-2 exclusions of four t4 values at q = 13 (lemma-free)

These four (k, s, t4) items are excluded by exactly verified level-2 certificates, **without Lemma P or Lemma Delta**
(the environment variable `LEMMAS` was unset for both programs; the verifier prints `unconditional (no lemma
filters)`). They are the values that `compute/l2cat/items.py` removes from the level-1 windows of
`results/counting/verify_out_p13.txt` (paper: Proposition "level-2 window exclusions", next to Theorem poly).

| item | spectrum t | integer level-1 type vectors | level-2 certificates verified | certificate (sha256) |
|---|---|---|---|---|
| 6-24, t4 = 33 | (120, 6, 24, 33) | 1 | 1/1 | `cert_l2bb_p13_k6_s24_t33.json` (c8805e3b3219da97...) |
| 7-24, t4 = 31 | (122, 0, 30, 31) | 4 | 4/4 | `cert_l2bb_p13_k7_s24_t31.json` (fb20a4bb1702da66...) |
| 7-24, t4 = 32 | (121, 3, 27, 32) | 439 | 439/439 | `cert_l2bb_p13_k7_s24_t32.json.gz` (uncompressed: 318051b598e23e89...) |
| 10-33, t4 = 73 | (80, 0, 30, 73) | 6 | 6/6 | `cert_l2bb_p13_k10_s33_t73.json` (2a61f20495c43ec6...) |

Full sha256 of the uncompressed JSON files:
```
c8805e3b3219da970fb14161273f1b0be1bc2f4b231e2c0843f7d9ffa92cbd87  cert_l2bb_p13_k6_s24_t33.json
fb20a4bb1702da664f0ab245d7cb32002b485691740c4d2c019715c3a9009903  cert_l2bb_p13_k7_s24_t31.json
318051b598e23e89ad0a1dc39188736ca07d0d62b4038694f9f9d0ca6227ad8f  cert_l2bb_p13_k7_s24_t32.json
2a61f20495c43ec670c1f04f629f9ceb26cc48c2523c83b4d8d09cec4d323dab  cert_l2bb_p13_k10_s33_t73.json
```

`out_<k>-<s>-<t4>.txt`: the generator output and the verifier output of each item. Each verifier output ends with
`CASE IMPOSSIBLE (k,s,t4) = ...`: the verifier (stdlib, `fractions.Fraction`) re-enumerates the types, rebuilds the
level-1 rows, re-checks the presolve bounds and the branch-and-bound tree (so the listed vectors are all integer
level-1 solutions) and checks a level-2 Farkas certificate for every listed vector. See the docstring of
`compute/l2cat/verify_l2bb.py` for the exact statement.

Reproduce (repo root; about 1 min in total; numpy, scipy, highspy are needed by the generator only):
```
for it in "6 24 33" "7 24 31" "7 24 32" "10 33 73"; do set -- $it
  env -u LEMMAS P=13 python3 compute/l2cat/l2bb.py $1 $2 $3 c.json
  env -u LEMMAS P=13 python3 compute/l2cat/verify_l2bb.py c.json; done
# re-verify the archived files:
gunzip -k cert_l2bb_p13_k7_s24_t32.json.gz
for f in cert_l2bb_p13_*.json; do env -u LEMMAS P=13 python3 ../../../compute/l2cat/verify_l2bb.py $f; done
```
The generator is deterministic up to LP tie-breaking, so a re-run may give a different certificate file (and hash);
any file accepted by the verifier proves the item.

Run on 10 December 2026, locally: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, highspy 1.16.1;
`compute/l2cat/l2bb.py` sha256 6f8ae8318bbd8e59..., `compute/l2cat/verify_l2bb.py` sha256 3a1c95450fe4ba12...
Generation 4-31 s per item, verification under 1 min per item.

Remarks. 7-24 with t4 = 31 is also excluded by Theorem poly (with Lemmas P and Delta); the certificate here does not
use the lemmas, so this exclusion does not depend on Lemma Delta. 7-24 with t4 = 32 was earlier reported killed with
a patched generator that also applied the lemma filters (`results/counting/polynomial/NOTE.md`); plain level 2
suffices, as recorded there. The counts (1, 4, 439, 6) agree with the independent reproduction of the
2026-12-10 audit (`notes/research/2026-12-10_q13_audit/report.md`).
