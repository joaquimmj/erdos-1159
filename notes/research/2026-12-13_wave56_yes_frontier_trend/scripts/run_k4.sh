#!/bin/bash
# k = 4 Singer-orbit unions, cap 7, |S| in [2p, 6p], 120 s per (d, f); sample primes in 211..409
for p in 211 229 263 281 283 307 337 359 409; do python3 singerk.py $p 4 7 2 6 120 >> ../out/k4_cap7.jsonl; done
